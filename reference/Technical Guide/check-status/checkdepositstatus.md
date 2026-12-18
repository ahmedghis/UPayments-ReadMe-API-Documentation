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

A **deposit** is when the sales amount collected by UPayments for a transaction has been transferred to the merchant's bank account. Use this endpoint with the transaction's `track_id` (for example `01a286542e2f8742f2d611678d6e4399v2`) to check whether that payment has been deposited.

> ❗️ Rate Limiting: This endpoint is rate-limited to 800 requests per minute, the same as all UPayments APIs. Exceeding this limit will result in your API client being temporarily blocked.