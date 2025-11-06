---
title: Get refund status
excerpt: ''
api:
  file: upayment-api-documentation-6.json
  operationId: checkRefund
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

This API is designed for checking the refund status of a transaction based on the order\_id received after successful payment. 

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request

You have to pass the **order\_id** which received a response from the [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) API or from [Webhook](https://developers.upayments.com/reference/webhook)

## Response Model

```json Refund Status Response
{
  "status": true,
  "message": "Response received successfully",
  "data": {
    "refund": [
      {
        "order_id": "k4eJmnNR8p9c7cf29bc74e46feabbff746da2eae57v29c7cf354d55441108e82c3fc8c879656",
        "is_refunded": false,
        "refunded_date": null
      },
      {
        "order_id": "k4eJmnNR8p9c7cf29bc74e46feabbff746da2eae57v29c7d2c6a6c6545f7b38e326a409a5c2a",
        "is_refunded": true,
        "refunded_date": "2024-07-11 17:38:00"
      }
    ]
  }
}
```
