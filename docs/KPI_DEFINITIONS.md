# KPI Definitions (People Analytics Demo)

This note documents the KPI definitions used in the demo Power BI report. In a real HR analytics setup, align these definitions with HR/Finance stakeholders and document exceptions.

## Core concepts
- **As-of date**: The date used to determine whether an employee is active (e.g., end of month).
- **Active employee**: `hireDate <= AsOfDate` AND (`terminationDate` is blank OR `terminationDate` > AsOfDate).
- **FTE**: Full-time equivalent (e.g., 1.0, 0.8). **FTE headcount** sums FTE for active employees.

## KPIs
1. **Active Headcount**: Distinct count of active employees as of the selected date.
2. **Active FTE**: Sum of FTE for active employees as of the selected date.
3. **Hires (in period)**: Count of employees with hireDate in the selected period.
4. **Exits (in period)**: Count of employees with terminationDate in the selected period.
5. **Turnover Rate**: Exits / Average active headcount (simple start–end average).
6. **Average Tenure (Active)**: Average (AsOfDate − hireDate) in years (days / 365.25).

## Data quality rules (minimum)
- No duplicate `personIdExternal` in employee master.
- `terminationDate >= hireDate` when present.
- Mandatory fields: country, location, department (define list).
- FTE within expected range (0 < fte <= 1.0).
