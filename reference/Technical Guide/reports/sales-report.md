---
api:
  file: upayments-api.json
  operationId: sales-report
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

## Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

This API allows merchants to integrate their ERP or inventory systems (e.g., SAP, Oracle, etc.) for automated reporting, reconciliation, and operational processing.

**Pagination and date-filtering constraints for the Sales Report endpoint:**

- **perPage:** Must be an integer between 1 and 100.
- **page:** Must be an integer with a minimum value of 1.
- **fromDate & toDate:** Must follow the YYYY-MM-DD format. Both parameters are mutually required (if one is provided, the other must also be included).
- **Date Range Limit:** The span between fromDate and toDate cannot exceed 3 months.
