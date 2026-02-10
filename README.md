# People Analytics Demo (SuccessFactors-shaped) — Power BI + Python

A **portfolio-ready** mini-project demonstrating:
- HR KPI definitions (headcount, hires, exits, turnover, tenure)
- data reliability/validity checks
- Power BI measures + visuals

Data is **synthetic** and shaped like common SAP SuccessFactors exports so you can later swap in real extracts.

## Quick start
1. Open Power BI Desktop
2. Import CSVs from `data/`
3. Follow `docs/POWERBI_STEPS.md`
4. Add screenshots to `docs/screenshots/`

## Data quality
Run:
```bash
python scripts/data_quality_checks.py
```

## Docs
- KPI note: `docs/KPI_DEFINITIONS.md`
- Data dictionary: `docs/DATA_DICTIONARY.md`
- SuccessFactors notes: `docs/SUCCESSFACTORS_NOTES.md`
