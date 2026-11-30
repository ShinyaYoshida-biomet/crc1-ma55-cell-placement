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
