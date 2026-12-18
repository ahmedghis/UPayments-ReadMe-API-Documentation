---
api:
  file: upayments-api.json
  operationId: voidAuthorization
hidden: false
metadata:
  robots: index
next:
  pages:
    - slug: authorize
      title: Authorize
      type: endpoint
    - slug: capture
      title: Capture
      type: endpoint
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

## Request Model

`{order_id}` in the path is the `order.id` you sent in `POST /authorize`. Void supports full void only. To release part of a hold, capture a lower amount instead: the remaining balance is voided automatically.

The request is a POST request with the following parameters:

| Input Parameter | Type                                                                                                                                               | Length | Description                                                                                                              |
| :-------------- | :------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :----------------------------------------------------------------------------------------------------------------------- |
| order           | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor> | \-     | Required. `order.id` must be the `order.id` sent in `POST /authorize`. Void always releases the full authorized amount. |

```json Body Request
{    
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 0.01
    }
}
```

## Response Model

| Input Parameter                   | Type         | Max Length | Description                                                                    |
| :-------------------------------- | :----------- | :--------- | :----------------------------------------------------------------------------- |
| status                            | Boolean      | 100        | `true `if the void request was successfully processed.                         |
| message                           | String       | 100        | A descriptive message regarding the operation.                                 |
| data.payMit.result                | String       | 100        | The result status from the payment gateway (e.g., "SUCCESS").                  |
| data.payMit.order.status          | String       | 20         | The new status of the order (e.g., "VOID").                                    |
| data.transactionData.redirect_url | String (URL) | 255        | Full URL containing all transaction details for logging/notification purposes. |

```json Success Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "payMit": {
            "result": "SUCCESS",
            "order": {
                "status": "VOID"
            }
        },
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=7618068836316276204807&result=VOIDED&post_date=&tran_id=&ref=019a33decb4ac93ebd92b531c60ecb8e&track_id=019a33de7a051a6979fd488dfc3da0ea&auth=&order_id=019a33decb47ff29650c2370edf59407&requested_order_id=202210101255255144669&refund_order_id=019a33decb47ff29650c2370edf59407&payment_type=card&invoice_id=19124092&transaction_date=2025-10-30 09:10:48&receipt_id=019a33decb47ff29650c2370edf59407"
        }
    }
}
```
```json Forbidden Response
{
    "status": false,
    "message": "Transaction is partially captured. We can not proceed for VOID",
    "data": []
}
```
