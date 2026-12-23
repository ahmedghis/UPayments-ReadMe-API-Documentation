---
title: Delete Refund (Cancel Refund)
excerpt: Single Delete Refund (Cancel Refund) by order id
api:
  file: upayments-api.json
  operationId: delete-refund
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

### Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

> ❗️ Refunds can be deleted (canceled) if they are 'initiated' and not "refunded".
>
> Once the refund request is refunded or deposited, it cannot be deleted (canceled).
>
> * **`requireApproval: 0`:** you can delete the refund until it is refunded or deposited.
> * **`requireApproval: 1`:** you can't delete it while it waits for approval. The refund is created only after someone approves it in the UPayments Dashboard.

The request is a POST request with the following parameters:

| Input Parameter | Type              | Length | Description                                                                                                              |
| :-------------- | :---------------- | :----- | :----------------------------------------------------------------------------------------------------------------------- |
| orderId         | string, mandatory | 255    | Pass order ID which is received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.        |
| refundOrderId   | string, mandatory | 255    | Pass refund order ID which is received in [Create Single Refund](https://developers.upayments.com/reference/refund) API. |

## Request Model

```json Single Delete Refund Request
{
    "orderId" : "k4eJmnNR8pME3OdxVO6m202210101255255144669168767109617317875056497d138ae43fpQ7MVOgvFkaeLckgydR7zPdt6vNiVpNa",
    "refundOrderId" : "pQ7MVOgvFkaeLckgydR7zPdt6vNiVpNa"
}
```

## Response Model

```json Single Delete Refund Response
{
    "status": true,
    "message": "Refund Invoice is deleted",
    "data": {
        "order_id": "k4eJmnNR8pME3OdxVO6m202210101255255144669168767109617317875056497d138ae43fpQ7MVOgvFkaeLckgydR7zPdt6vNiVpNa",
        "refund_order_id": "pQ7MVOgvFkaeLckgydR7zPdt6vNiVpNa"
    }
}
```