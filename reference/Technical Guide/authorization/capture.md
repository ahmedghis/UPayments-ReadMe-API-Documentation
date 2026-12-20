---
api:
  file: upayments-api.json
  operationId: captureAuthorization
hidden: false
metadata:
  robots: index
next:
  pages:
    - slug: void
      title: Void
      type: endpoint
    - slug: authorize
      title: Authorize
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

`{order_id}` in the path is the `order.id` you sent in `POST /authorize`. If you capture less than the authorized amount, the remaining balance is released automatically.

The request is a POST request with the following parameters:

| Input Parameter | Type                                                                                                                                               | Length | Description                                                             |
| :-------------- | :------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :---------------------------------------------------------------------- |
| order           | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#order-model">Object (Order Model)</Anchor> | \-     | Required. `order.id` must be the `order.id` sent in `POST /authorize`; the amount is the amount to capture (less than or equal to the authorized amount). |
| extraMerchantData | Array of objects, optional | \- | Split the captured amount between sub-merchants. Same fields as in the [Multi-merchant API](https://developers.upayments.com/reference/multi-merchant-api); the amounts must add up to `order.amount`. |

```json Single Merchant Example
{
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    }
}
```
```json Multi Merchant Example
{
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 50
    }
    ,
    "extraMerchantData": [
        {
            "amount": 20,
            "knetCharge": 4,
            "knetChargeType": "fixed",
            "ccCharge": 10,
            "ccChargeType": "percentage",
            "ibanNumber": "KW60NBOK0000000000002031464943"
        },
        {
            "amount": 30,
            "knetCharge": 2,
            "knetChargeType": "fixed",
            "ccCharge": 5,
            "ccChargeType": "percentage",
            "ibanNumber": "KW76BRGN0000000000007096421001"
        }
    ]
}
```

## Response Model

| Input Parameter                   | Type         | Max Length | Description                                                                    |
| :-------------------------------- | :----------- | :--------- | :----------------------------------------------------------------------------- |
| status                            | Boolean      | 100        | `true `if the capture request was successfully processed.                      |
| message                           | String       | 100        | A descriptive message regarding the operation.                                 |
| data.payMit.result                | String       | 100        | The result status from the payment gateway (e.g., "SUCCESS").                  |
| data.payMit.order.status          | String       | 20         | The new status of the order (e.g., "CAPTURED").                                |
| data.transactionData.redirect_url | String (URL) |            | Full URL containing all transaction details for logging/notification purposes. |

```json Success Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "payMit": {
            "result": "SUCCESS",
            "order": {
                "status": "CAPTURED"
            }
        },
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=&result=CAPTURED&post_date=&tran_id=016153570198200&ref=019a302bcd9e55ce7c3208e055ee9005&track_id=019a302add7303c3eeaa45a85772eab6&auth=iWGzjmc7noq9dPYNRqP0&order_id=019a302bcd9c14455bdbccb285bbba96&requested_order_id=202210101255255144669&refund_order_id=019a302bcd9c14455bdbccb285bbba96&payment_type=card&invoice_id=19124080&transaction_date=2025-10-30 08:10:09&receipt_id=019a302bcd9c14455bdbccb285bbba96"
        }
    }
}
```
```json Forbidden Response
{
    "status": false,
    "message": "Total authorized amount already captured",
    "data": []
}
```