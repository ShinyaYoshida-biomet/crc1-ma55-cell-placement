# Project Instructions

Two published analyses of the same colorectal cancer dataset placed cell MA_55 on different branches. This CBIO7501 capstone asks how sensitive that placement is to two mutation calls in MA_55.

## Verify the CRC1 input

From the repository root, run:

```bash
pixi install --locked
pixi run verify-input
```

The first run downloads four public files to `data/raw/`. Subsequent runs reuse
files that match the recorded SHA-256 checksums. The verifier decodes the top
panel of Leung et al.’s Supplemental Figure 7 and compares each call with the
SPhyR matrix by cell ID and site. It stops if a call differs.

The earlier investigation found 2,848 matching calls (2,043 wild type, 614
mutant, and 191 missing). The command also prints the 16 calls for MA_55.
[Input sources](data/README.md)

## Reproduce the MA_55 placements and report

From the repository root, run:

```bash
pixi install --locked
pixi run reproduce
```

The first run downloads the [public fit archive](https://github.com/ShinyaYoshida-biomet/crc1-ma55-cell-placement/releases/tag/crc1-fits-v1).
You can run both commands without signing in to GitHub. The workflow checks
the published mutation matrix, verifies the archive's SHA-256, and writes
`results/placement.tsv`. Open `reports/ma55.html` to read the rendered report with its figure and refit table. Verified downloads are reused on subsequent runs.

Each row compares MA_55 with either primary cell PA_62 or metastatic cell
MA_54. `same_group_in_MCC` compares their immediate parents in the summary
tree. `draws_together` counts saved partitions in which the two cells
shared a clone. The unit of each denominator is one saved draw from that
run. To inspect the focal comparison:

```bash
awk -F '\t' 'NR == 1 || $5 == "MA_54"' results/placement.tsv
```

The two longer runs use the complete matrix. The six short refits use two
independent starts for each input condition. For each refit the workflow
checks all input calls and the order of cell labels. A masked input must
match the public matrix with exactly one change at MA_55, from mutant to
missing at the named site. The analysis starts from the archived fits
created in our earlier investigation. It recomputes placements without
launching the SiCloneFit sampler. [Fitted input provenance](data/README.md)
