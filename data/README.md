# Sources for the CRC1 mutation matrix

Leung et al. measured mutations in individual cells from patient CRC1. The top
panel of Supplemental Figure 7 (PDF page 13) shows the calls for 178 cells at
16 sites. MA_55 is one of the cells collected from the liver metastasis.
[Measurement study](https://doi.org/10.1101/gr.209973.116) ·
[Supplemental Figure 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC5538546.1/supp_gr.209973.116_Supplemental_Figures_Tables.pdf#page=13)

The SPhyR archive supplies a machine-readable transcription of the same
measurements. We use revision `a3b0ebefa6de4d8d804c85a14fc69fe101b7c4eb`.
[Pinned SPhyR data directory](https://github.com/elkebir-group/SPhyR/tree/a3b0ebefa6de4d8d804c85a14fc69fe101b7c4eb/data/CRC)

| File | How to read it |
| --- | --- |
| `CRC1.SiFit.input` | Each row begins with a zero-based site index, followed by one call per cell. |
| `CRC1_cell.labels` | Cell IDs in matrix column order. |
| `CRC1_SNV.labels` | Site labels in matrix row order. |

A call of 0 means wild type, 1 means mutant, and 3 means missing. To verify
the transcription, pair each call in the figure with the matrix entry for the
same cell ID and site label. The comparison covers all 2,848 entries,
including missing calls. It checks the input used to study MA_55's placement.

## SiFit trees used for the placement comparison

`data/sifit/CO5a.nwk`, `CO5b.nwk` and `CO5c.nwk` are the three independently
fitted complete-data CRC1 trees from our earlier investigation. Report runs 1, 2 and 3 correspond to file and TSV identifiers A, B and C, respectively.
They are archived inputs to this replay, distributed under CC BY 4.0 with attribution
to Shinya Yoshida. File hashes and run labels are in [placement.toml](placement.toml).
The replay uses the original distance calculation and R PAM/silhouette grouping
scripts. To inspect all twelve candidate groupings, open `results/sifit_placement.tsv`.
[SiFit methods](https://doi.org/10.1186/s13059-017-1311-2)

## SiCloneFit fits used for the placement comparison

The capstone uses our own CRC1 fits, generated with the SiCloneFit singlet
implementation. The paper describes the algorithm. The source and checksum
for our archive are specified in [placement.toml](placement.toml).
[SiCloneFit methods](https://doi.org/10.1101/gr.243121.118)

| Archive path | Origin in the earlier CRC1 investigation |
| --- | --- |
| `long/A`, `long/B` | The two long complete-data runs, numbered 1 and 2 in the report. Files named `tree.nwk` and `partitions.txt` are byte copies of `clone{A,B}.nwk` and `clone{A,B}_partitions.txt`, respectively. The columns follow the published CRC1 cell label order. |
| `short/{condition}_{start}` | From the corresponding directory in `refit_siclonefit.tar.gz`. Each contains the run’s `cells` and `input.txt`, plus `mcc.nwk` and `samples_0_clusters.txt` renamed to `tree.nwk` and `partitions.txt`. |

The long runs requested 250 burn-in and 1,000 sampling iterations, with 50
inner tree updates. The short runs requested 100 burn-in and 300 sampling
iterations, with 15 inner updates and a print interval of 10. All runs use
one patient. The count of draws within a run and the count of independent
runs describe different sources of variation.

## Reuse terms

| Material | Source and terms |
| --- | --- |
| Leung et al. publication and source figure | The publisher lists CC BY-NC 4.0 for the article. Consult the source notice when reusing the figure. [Article](https://doi.org/10.1101/gr.209973.116) · [License](https://creativecommons.org/licenses/by-nc/4.0/) |
| SPhyR transcription and cell/site labels | The repository carries a BSD 3-Clause software license. Its CRC data notes credit Leung et al. and give no separate grant for the measurements. [SPhyR license](https://github.com/elkebir-group/SPhyR/blob/a3b0ebefa6de4d8d804c85a14fc69fe101b7c4eb/LICENSE) · [CRC data notes](https://github.com/elkebir-group/SPhyR/blob/a3b0ebefa6de4d8d804c85a14fc69fe101b7c4eb/data/CRC/README.md) |
| Capstone fit archive | The project's original inferred trees and partition outputs are available under CC BY 4.0 with attribution to Shinya Yoshida. The bundled input matrices and labels come from the sources above and retain their upstream terms. [Archive](https://github.com/ShinyaYoshida-biomet/crc1-ma55-cell-placement/releases/tag/crc1-fits-v1) · [License](https://creativecommons.org/licenses/by/4.0/) |
