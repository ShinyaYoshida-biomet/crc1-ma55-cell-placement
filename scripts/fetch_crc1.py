"""Retrieve and validate the four public CRC1 inputs from data/checksums.sha256."""
import hashlib
from pathlib import Path
import subprocess
import tempfile

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = DATA / "raw"
MATRIX_BASE = "https://raw.githubusercontent.com/elkebir-group/SPhyR/a3b0ebefa6de4d8d804c85a14fc69fe101b7c4eb/data/CRC"
SUPPLEMENT = "https://pmc-oa-opendata.s3.amazonaws.com/PMC5538546.1/supp_gr.209973.116_Supplemental_Figures_Tables.pdf"

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

RAW.mkdir(parents=True, exist_ok=True)
for line in (DATA / "checksums.sha256").read_text().splitlines():
    expected, name = line.split()
    target = RAW / name
    if target.is_file() and digest(target) == expected:
        print(f"{name}: OK (cached)")
        continue
    url = SUPPLEMENT if name == "Leung_2017_supplement.pdf" else f"{MATRIX_BASE}/{name}"
    with tempfile.TemporaryDirectory(dir=RAW) as temp:
        download = Path(temp) / name
        subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error",
                        "--retry", "3", "--output", str(download), url], check=True)
        if digest(download) != expected:
            raise SystemExit(f"SHA-256 mismatch for {name} from {url}")
        download.replace(target)
    print(f"{name}: OK")
