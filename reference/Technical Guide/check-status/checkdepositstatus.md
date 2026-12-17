---
title: Get Deposit Status
excerpt: >-
  This API allows you to retrieve the deposit status of a transaction using the
  trackId obtained from a successful payment.
api:
  file: upayments-api.json
  operationId: checkdepositstatus
deprecated: false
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

> ❗️ Rate Limiting: This endpoint is rate-limited to 30 requests per minute. Exceeding this limit will result in your API client being temporarily blocked.