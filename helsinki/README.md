# Helsinki

Helsinki replication of the heat-conditioned accessibility workflow, extended with trajectory data.
Everything for Helsinki lives in this folder.

```text
helsinki/
├── config.py        paths and parameters, imported by every notebook
├── index.qmd        Quarto page, published at /helsinki/
├── figures/         figures used by index.qmd (committed)
├── notebooks/       00–14, run in order
├── data/
│   ├── raw/         not committed
│   ├── interim/     not committed
│   ├── processed/   not committed
│   └── trajectories/  personal data, never committed
└── outputs/         not committed
```

## Notebooks and their Toronto counterparts

| Helsinki | Stage | Toronto (`notebooks_toronto_v02`) |
|---|---|---|
| 00 | Environment check | 00 |
| 01 | Study area | 01 |
| 02 | Urban form inputs | 02 |
| 03 | Building height enrichment | 03 |
| 04a, 04b | SOLWEIG inputs, terrain | 04a, 04b |
| 05 | UTCI screening and scenario selection | 11 |
| 06 | Batch SOLWEIG | 05, 12 |
| 07 | Thermal network | 06, 13 |
| 08 | Heat-conditioned accessibility | 07 |
| 09 | City bike station-day panel | 08, 10 |
| 10 | Trajectory preparation | new |
| 11 | Trajectory route choice and λ | new |
| 12 | Accessibility–mobility link | 09, 14 |
| 13 | Robustness | 15 |
| 14 | Final synthesis and Quarto assets | 16 |

Toronto's single-day and multi-day notebooks are merged, because Helsinki goes straight to the multi-scenario design. Scenario selection moves up to 05 so the hot days are chosen before any SOLWEIG run.

## Open decisions

Marked `DECIDE` in `config.py`: study centre and extent, thermal domain, study period, anchor date.

## Trajectory data

Raw and map-matched trajectories stay in `data/trajectories/` and are ignored by git. Publish edge-level aggregates only, and clear cell outputs in notebooks 10 and 11 before committing.
