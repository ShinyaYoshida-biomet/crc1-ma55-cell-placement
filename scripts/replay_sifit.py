"""Recover SiFit group assignments from three archived, complete-data CRC1 trees."""

import csv
import hashlib
import io
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
RAW = ROOT / "data/raw"


def main():
    with (ROOT / "data/placement.toml").open("rb") as stream:
        trees = tomllib.load(stream)["sifit"]["trees"]
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=results) as tmp:
        distances = Path(tmp) / "distances.tsv"
        output = Path(tmp) / "sifit_placement.tsv"
        with output.open("w", newline="") as table:
            writer = csv.writer(table, delimiter="\t", lineterminator="\n")
            for index, spec in enumerate(trees):
                tree = ROOT / "data/sifit" / spec["file"]
                if hashlib.sha256(tree.read_bytes()).hexdigest() != spec["sha256"]:
                    raise ValueError(f"SiFit tree checksum mismatch: {tree.name}")
                labels = RAW / "CRC1_cell.labels"
                with distances.open("w") as handle:
                    subprocess.run([sys.executable, SCRIPTS / "tree_distances.py", tree, labels],
                                   stdout=handle, check=True)
                out = subprocess.check_output(["Rscript", "--vanilla", SCRIPTS / "check_sifit.R",
                                               distances, RAW / "CRC1.SiFit.input", labels], text=True)
                rows = csv.reader(io.StringIO(out), delimiter="\t")
                header = next(rows)
                if index == 0:
                    writer.writerow(["run", *header])
                for row in rows:
                    writer.writerow([spec["run"], *row])
        output.replace(results / output.name)


if __name__ == "__main__":
    main()
