---
api:
  file: sandbox-api-base-url.json
  operationId: sales-report
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
This API allows merchants to integrate their ERP or inventory systems (e.g., SAP, Oracle, etc.) for automated reporting, reconciliation, and operational processing.

**Pagination and date-filtering constraints for the Sales Report endpoint:**

- **perPage:** Must be an integer between 1 and 100.
- **page:** Must be an integer with a minimum value of 1.
- **fromDate & toDate:** Must follow the YYYY-MM-DD format. Both parameters are mutually required (if one is provided, the other must also be included).
- **Date Range Limit:** The span between fromDate and toDate cannot exceed 3 months.
