# Power BI Build Steps (Demo)

## Import
Power BI Desktop → **Get data** → Text/CSV:
- `data/Employee.csv`
- `data/EmpJob_Current.csv`
- `data/InternalMoves.csv` (optional)
- `data/Absence.csv` (optional)

In Power Query:
- Set date columns to **Date**
- Trim/clean department/location text

## Model
Create a Date table:

```DAX
Date = CALENDAR ( DATE(2019,1,1), DATE(2026,12,31) )
```

Relationships:
- Employee[personIdExternal] 1-* EmpJob_Current[personIdExternal]
- Employee[personIdExternal] 1-* InternalMoves[personIdExternal]
- Employee[personIdExternal] 1-* Absence[personIdExternal]

Keep Date relationships inactive to hire/termination and use measures with USERELATIONSHIP.

## Measures (starter set)

```DAX
AsOfDate = MAX ( 'Date'[Date] )

Active Headcount =
VAR d = [AsOfDate]
RETURN
CALCULATE (
    DISTINCTCOUNT ( Employee[personIdExternal] ),
    FILTER (
        Employee,
        Employee[hireDate] <= d
            && ( ISBLANK ( Employee[terminationDate] ) || Employee[terminationDate] > d )
    )
)

Active FTE =
VAR d = [AsOfDate]
RETURN
CALCULATE (
    SUM ( Employee[fte] ),
    FILTER (
        Employee,
        Employee[hireDate] <= d
            && ( ISBLANK ( Employee[terminationDate] ) || Employee[terminationDate] > d )
    )
)

Hires =
CALCULATE (
    DISTINCTCOUNT ( Employee[personIdExternal] ),
    USERELATIONSHIP ( 'Date'[Date], Employee[hireDate] )
)

Exits =
CALCULATE (
    DISTINCTCOUNT ( Employee[personIdExternal] ),
    USERELATIONSHIP ( 'Date'[Date], Employee[terminationDate] )
)

Voluntary Exits =
CALCULATE ( [Exits], Employee[voluntaryTerminationFlag] = TRUE() )

Turnover Rate =
VAR avgHC =
    DIVIDE (
        CALCULATE ( [Active Headcount], DATEADD ( 'Date'[Date], -1, MONTH ) )
            + [Active Headcount],
        2
    )
RETURN
DIVIDE ( [Exits], avgHC )
```

## Visuals (minimum viable)
Page 1: **Executive Snapshot**
- KPI cards: Active Headcount, Active FTE, Hires, Exits, Turnover Rate
- Line chart: Active Headcount by Month
- Bar: Turnover Rate by Department
- Slicers: Country, Department, Employment Type

Page 2: **Attrition Deep Dive**
- Stacked bar: Exits by voluntary vs involuntary
- Table: Department, Exits, Turnover Rate
