# R1 validation record

KiCad 10.0.6 was run on the published project copy. The schematic netlist export completed successfully.

| Check | Findings |
| --- | ---: |
| ERC errors and warnings | 0 |
| PCB DRC errors and warnings | 0 |
| Unconnected PCB items | 0 |
| Schematic-to-PCB differences | 0 |

These are results under the R1 project and KiCad rules. The CLI lists the following checks as ignored:

- ERC: single-use global labels, four-way junctions, simulation-model issues and footprint filters.
- DRC: missing courtyards, track centering on vias, tuning-profile track geometries, symbol footprint filters and footprint type versus pad mismatch.

The published [Gerber and drill ZIP](../fabrication/r1/gerber-and-drill-review.zip) passed ZIP integrity checks. It contains top/bottom copper, mask, paste and silkscreen, the board outline, job data, and separate PTH/NPTH files. The [drill report](../fabrication/r1/drill-report.txt) records six plated encoder slots and four 3.2 mm unplated holes. [SHA-256 manifest](SHA256SUMS.txt)

Physical fit, power-up, encoder behavior, display, wireless operation and dual-channel audio require testing with an assembled board. See the [R1 review guide](r1-review.md).
