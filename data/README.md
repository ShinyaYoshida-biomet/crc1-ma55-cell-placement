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
