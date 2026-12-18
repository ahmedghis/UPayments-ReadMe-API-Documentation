---
title: 'Delete Multi-merchant Refund'
excerpt: ''
api:
  file: upayments-api.json
  operationId: delete-multi-merchant-refund
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

> ❗️ A multi-merchant refund can be deleted (canceled) only while its status is **initiated**. Once it is refunded, it can't be canceled.

### Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

The request is a POST request with the following parameters:

| Input Parameter    | Type              | Length | Description                                                                                                                             |
| :----------------- | :---------------- | :----- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| generatedInvoiceId | string, mandatory | 255    | Pass Generated Invoice Id received in [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund) API. |
| orderId            | string, mandatory | 255    | Pass Order Id received in [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund) API.             |
| refundOrderId      | string, mandatory | 255    | Pass Refund Order Id received in [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund) API.      |
| refundArn          | string, mandatory | 255    | Pass Refund Arn received in [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund) API.           |

## Request Model

```json Multi-merchant Request
{
    "generatedInvoiceId": "bHo0SmxubGE2dg==",
    "orderId": "k4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
    "refundOrderId": "HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
    "refundArn": "20230613132906948529208806612"
}
```

## Response Model

```json Multi-merchant Delete Response
{
    "status": true,
    "message": "Refund invoice delete successfully",
    "data": {
        "order_id": "k4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
        "refund_order_id": "HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS"
    }
}
```