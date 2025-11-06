---
title: Check single refund status
excerpt: ''
api:
  file: upayment-api-documentation-6.json
  operationId: checkRefundStatus
deprecated: false
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Overview

This API is designed for checking the specific refund status of a transaction based on the orderId received after successfully creating a refund. 

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request

You have to pass the **orderId** which received a response from the [Create Refund](https://developers.upayments.com/reference/refund)

## Response Model

```json Single Refund Status Response
{
    "status": true,
    "message": "Response received successfully",
    "data": {
        "is_refunded": true,
        "refunded_date": "2024-06-11 17:16:51"
    }
}
```
