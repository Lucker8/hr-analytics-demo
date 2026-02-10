# Data Dictionary (Demo)

Synthetic employee data shaped like common SAP SuccessFactors exports.

## Tables
### Employee.csv
- personIdExternal, hireDate, terminationDate, terminationReason, voluntaryTerminationFlag
- fte, employmentType, gender, dateOfBirth
- country, location

### EmpJob_Current.csv
- personIdExternal, company, department, jobTitle, jobFamily, managerId
- effectiveStartDate, effectiveEndDate

### InternalMoves.csv (optional)
- personIdExternal, moveDate, moveType

### Absence.csv (optional)
- personIdExternal, absenceType, startDate, endDate, days
