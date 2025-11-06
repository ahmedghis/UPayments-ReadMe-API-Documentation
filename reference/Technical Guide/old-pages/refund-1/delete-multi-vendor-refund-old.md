---
title: Multi vendor delete refund
excerpt: Multi vendor delete refund
api:
  file: upayment-api-documentation-6.json
  operationId: delete-multi-vendor-refund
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

Overview Description

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

# Request Model

The request is a POST request with the following parameters:

| Input Parameter    | Type              | Length | Description                                                                                                                             |
| :----------------- | :---------------- | :----- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| generatedInvoiceId | string, mandatory | 255    | Pass Generated Invoice Id received in [Create Multi Vendor Refund](https://developers.upayments.com/reference/multi-vendor-refund) API. |
| orderId            | string, mandatory | 255    | Pass Order Id received in [Create Multi Vendor Refund](https://developers.upayments.com/reference/multi-vendor-refund) API.             |
| refundOrderId      | string, mandatory | 255    | Pass Refund Order Id received in [Create Multi Vendor Refund](https://developers.upayments.com/reference/multi-vendor-refund) API.      |
| refundArn          | string, mandatory | 255    | Pass Refund Arn received in [Create Multi Vendor Refund](https://developers.upayments.com/reference/multi-vendor-refund) API.           |

```json Multi Vendor Request
{
    "generatedInvoiceId": "bHo0SmxubGE2dg==",
    "orderId": "k4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
    "refundOrderId": "HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
    "refundArn": "20230613132906948529208806612"
}
```

# Response Model

```json Multi Vendor Delete Response
{
    "status": true,
    "message": "Refund invoice delete successfully",
    "data": {
        "order_id": "k4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
        "refund_order_id": "HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS"
    }
}
```
