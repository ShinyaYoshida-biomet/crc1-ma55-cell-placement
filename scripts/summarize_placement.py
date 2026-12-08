"""Recalculate CRC1 pairwise placements from archived SiCloneFit outputs."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import subprocess
import tempfile
import tomllib
from zipfile import ZipFile

from Bio import Phylo

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def fit_archive(spec):
    path = RAW / spec["asset"]
    if path.exists():
        if hashlib.sha256(path.read_bytes()).hexdigest() != spec["sha256"]:
            raise ValueError(f"Checksum mismatch for {path}. Move it aside and retry.")
        return path
    RAW.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=RAW) as directory:
        subprocess.run(["gh", "release", "download", spec["tag"], "--repo", spec["repository"],
                        "--pattern", spec["asset"], "--dir", directory], check=True)
        download = Path(directory) / spec["asset"]
        if hashlib.sha256(download.read_bytes()).hexdigest() != spec["sha256"]:
            raise ValueError(f"Release checksum mismatch for {download.name}")
        download.replace(path)
    return path


def matrix_rows(text):
    return [line.split() for line in text.splitlines()]


def validate_refit(archive, directory, cells, genes, matrix, cell, condition):
    if archive.read(f"{directory}/cells").decode().split() != cells:
        raise ValueError(f"Cell labels or their order differ in {directory}")
    expected = [row.copy() for row in matrix]
    if condition != "complete":
        i, j = genes.index(condition), 1 + cells.index(cell)
        if expected[i][j] != "1":
            raise ValueError(f"Expected an observed mutant call for {cell} at {condition}")
        expected[i][j] = "3"
    if matrix_rows(archive.read(f"{directory}/input.txt").decode()) != expected:
        raise ValueError(f"Archived matrix differs from the expected {condition} input in {directory}")


def tree_tip_parents(archive, directory, cells):
    tree = Phylo.read(io.StringIO(archive.read(f"{directory}/tree.nwk").decode()), "newick")
    parents = {tip.name.replace(" ", "_"): parent for parent in tree.find_clades()
               for tip in parent.clades if tip.is_terminal()}
    if set(parents) != set(cells) or len(tree.get_terminals()) != len(cells):
        raise ValueError(f"Tree tips differ from the cell labels in {directory}")
    return parents


def pair_counts(archive, directory, cells, cell, references):
    parents = tree_tip_parents(archive, directory, cells)
    focal = cells.index(cell)
    indices = [cells.index(ref) for ref in references]
    counts = [0] * len(indices)
    total = 0
    with archive.open(f"{directory}/partitions.txt") as partitions:
        for total, line in enumerate(partitions, 1):
            groups = line.split()
            if len(groups) != len(cells):
                raise ValueError(f"Wrong cell count in {directory}, draw {total}")
            for j, index in enumerate(indices):
                counts[j] += groups[focal] == groups[index]
    if total == 0:
        raise ValueError(f"No saved assignments in {directory}")
    return [(cell, ref, parents[cell] is parents[ref], count, total)
            for ref, count in zip(references, counts, strict=True)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "placement.tsv")
    args = parser.parse_args()
    with (ROOT / "data" / "placement.toml").open("rb") as stream:
        settings = tomllib.load(stream)
    cfg = settings["analysis"]
    cells = (RAW / "CRC1_cell.labels").read_text().split()
    genes = (RAW / "CRC1_SNV.labels").read_text().split()
    matrix = matrix_rows((RAW / "CRC1.SiFit.input").read_text())
    rows = []
    with ZipFile(fit_archive(settings["archive"])) as archive:
        for start in cfg["long_starts"]:
            for pair in pair_counts(archive, f"long/{start}", cells, cfg["cell"], cfg["references"]):
                rows.append(("long", "complete", start, *pair))
        for start in cfg["refit_starts"]:
            for condition in cfg["conditions"]:
                directory = f"short/{condition}_{start}"
                validate_refit(archive, directory, cells, genes, matrix, cfg["cell"], condition)
                for pair in pair_counts(archive, directory, cells, cfg["cell"], cfg["references"]):
                    rows.append(("short", condition, start, *pair))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("fit", "condition", "start", "cell", "reference", "same_group_in_MCC",
                         "draws_together", "total_draws"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
