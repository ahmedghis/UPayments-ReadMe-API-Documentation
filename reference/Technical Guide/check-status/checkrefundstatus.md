---
title: Get Multi-merchant Refund Status
excerpt: >-
  This API is designed for checking the refund status of a transaction based on
  the order_id received after successful payment.
api:
  file: upayments-api.json
  operationId: checkrefundstatus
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

> 📘 You have to pass the **orderId** that was received in the response from the [Create Refund](https://developers.upayments.com/reference/refund)