# Where does colorectal cancer cell MA_55 belong?

Two published analyses of the same colorectal cancer dataset placed cell MA_55 on different branches. This CBIO7501 capstone asks how sensitive that placement is to two mutation calls in MA_55.

Author: Shinya Yoshida ([ORCID 0009-0003-2702-7166](https://orcid.org/0009-0003-2702-7166))

## Publication

This capstone reanalyzes the CRC1 measurements from Leung et al. The published SiFit and SiCloneFit trees motivate the comparison. [Measurement study](https://doi.org/10.1101/gr.209973.116) · [SiFit](https://doi.org/10.1186/s13059-017-1311-2) · [SiCloneFit](https://doi.org/10.1101/gr.243121.118)

## Results

MA_55 is a cell from a liver metastasis. We compared its placement relative to PA_62 (primary tumor) and MA_54 (liver metastasis) in our archived SiFit and SiCloneFit runs from the same patient.

| Comparison | Expected result |
| --- | --- |
| Three SiFit trees with all mutation calls | MA_55 grouped with MA_54 in runs 1 and 3 and with PA_62 in run 2. The selected group counts were 5, 2 and 3, respectively. |
| Two longer SiCloneFit runs with all mutation calls | MA_55 and MA_54 shared a clone in **146/999** saved draws in run 1 and **288/999** in run 2. |
| Six short runs with different starting points | The two cells grouped together in **2 of 2** complete-data summary trees and **0 of 4** summary trees after one MA_55 mutation call was hidden (either RBFOX1 or ZNF521). |

SiFit gave both placements with the same data and settings. The report appendix explores what happened when one call was hidden in SiCloneFit. With two independent runs per condition, the masking comparison cannot separate the effect of hiding the call from variation between runs.

<details>
<summary>Preview the appendix on the SiCloneFit masking experiment</summary>

![Quarto report comparing MA_55’s group in the six runs with all measurements or with one call hidden.](docs/images/ma55-report.png)

</details>

## Reproduce the results

Install [Pixi](https://pixi.prefix.dev/latest/) and use an internet connection for the first run. The lockfile covers Apple Silicon macOS and x86-64 Linux.

```bash
git clone https://github.com/ShinyaYoshida-biomet/crc1-ma55-cell-placement.git
cd crc1-ma55-cell-placement
pixi install --locked
pixi run reproduce
```

After computing both placement tables, Pixi runs `quarto render reports/ma55.qmd` to generate `reports/ma55.html`. The first run retrieves the public inputs and checks their SHA-256 hashes. Later runs reuse verified downloads.

## How the workflows fit together

### How Pixi builds this report

Pixi checks the DNA measurements, groups cells from the SiFit trees, and reads the SiCloneFit results. Quarto uses the two result tables to build this report.

```mermaid
flowchart TD
    fetch["Get the CRC1 data"] --> verify["Check the DNA calls against Figure S7"]
    verify --> placement["Find MA_55’s group in 8 SiCloneFit runs"]
    verify --> sifit["Group cells from 3 SiFit trees"]
    placement --> report["Build the HTML report"]
    sifit --> report
```

### What the earlier Nextflow workflow did

SaigenBio exported the workflow we used to compare the papers. Steps 6 and 7
hide one measurement while keeping the fitted model fixed. The masking table
above comes from a different experiment where we fitted SiCloneFit again.

```mermaid
flowchart LR
    matrix["2 · Check the DNA calls"]
    sifit["3 · Group cells from 3 SiFit trees"]
    omitA["6 · Hide one call in run 1"]
    omitB["7 · Hide one call in run 2"]
    papers["1 · Read the figures from both papers"]
    cloneA["4 · Count shared clones in run 1"]
    cloneB["5 · Count shared clones in run 2"]
    pdf["8 · Make the comparison PDF"]
    matrix --> sifit
    matrix --> omitA
    matrix --> omitB
    sifit --> pdf
    omitA --> pdf
    omitB --> pdf
    papers --> pdf
    cloneA --> pdf
    cloneB --> pdf
```

We ran all eight steps with Nextflow 25.10.4. All nine output files, including the comparison PDF, matched the earlier files byte for byte.

## Hardware

In the local macOS checkout, the installed Pixi environment used about 1.9 GiB and the downloaded files in `data/raw/` used 49 MiB. The workflow reads archived model fits and runs on a CPU.

## Outputs

After reproduction, open these files inside your local clone.

| Path | What to look for |
| --- | --- |
| `reports/ma55.html` | Open in a browser for the figure, the six short-run comparisons, and their interpretation. |
| `results/sifit_placement.tsv` | SiFit placements for each tree and each candidate group count. Read the row with `selected=TRUE` for each run. |
| `results/placement.tsv` | Read the underlying counts and compare them with the expected values in [Results](#results). |

Each SiCloneFit placement row compares MA_55 with either primary cell PA_62 or metastatic cell
MA_54. `same_group_in_MCC` compares their immediate parents in the summary
tree. `draws_together` counts saved partitions in which the two cells
shared a clone. The unit of each denominator is one saved draw from that
run. To inspect the focal comparison:

```bash
awk -F '\t' 'NR == 1 || $5 == "MA_54"' results/placement.tsv
```

The two longer SiCloneFit runs use the complete matrix. The six short SiCloneFit refits use two
independent starts for each input condition. For each refit the workflow
checks all input calls and the order of cell labels. A masked input must
match the public matrix with exactly one change at MA_55, from mutant to
missing at the named site. The analysis starts from the archived fits
created in our earlier investigation. It recomputes placements without
launching the SiCloneFit sampler. [Fitted input provenance](data/README.md)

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

## Data availability

The three small SiFit trees from our earlier investigation are bundled in `data/sifit/` and checksum-verified before use. The reproduction workflow downloads the CRC1 measurements and the archived SiCloneFit runs without a GitHub login. The data notes identify the original figure, machine-readable matrix, and versions used. [Data sources](data/README.md) · [Fit archive](https://github.com/ShinyaYoshida-biomet/crc1-ma55-cell-placement/releases/tag/crc1-fits-v1)

## Repository contents

The `scripts/` directory contains the download, verification, and placement analysis code. The `data/` directory records the sources, checksums, and settings. The [Quarto report](reports/ma55.qmd) renders the results.

## Cite

Shinya Yoshida. *Where does colorectal cancer cell MA_55 belong?* Research software. [Citation metadata](CITATION.cff)

## License

The analysis code uses the [MIT License](LICENSE). The original project text and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). For the mutation data and fit archive, see [input sources and reuse terms](data/README.md#reuse-terms).

## Contact

For questions or reproduction problems, [open a GitHub issue](https://github.com/ShinyaYoshida-biomet/crc1-ma55-cell-placement/issues/new).
