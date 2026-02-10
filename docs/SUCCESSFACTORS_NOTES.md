# Using SAP SuccessFactors with this demo

Swap synthetic CSVs with **real SuccessFactors** data when you have access.

## Option A — Export CSV from Report Center
Run a report in SuccessFactors Report Center and export as CSV, then import into Power BI.

Minimal export set:
- employee master / employment status
- job info (department, location, manager)
- termination info

## Option B — OData connection
SuccessFactors exposes OData APIs (v2/v4). In Power BI Desktop, use **Get Data → OData Feed** with your tenant’s endpoint.

⚠️ OData access requires permissions and is often restricted.
