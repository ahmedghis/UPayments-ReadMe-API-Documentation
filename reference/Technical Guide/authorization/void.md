---
title: Void
excerpt: >-
  The Void API is used to cancel a previously authorized transaction before any
  funds have been captured. This releases the reserved funds on the customer's
  card.
api:
  file: sandbox-api-base-url.json
  operationId: get_new-endpoint
deprecated: false
hidden: true
metadata:
  robots: index
---
## Request Model

The request is a POST request with the following parameters:

| Input Parameter | Type                                                                                                                                                                                                        | Length | Description                                                                                                              |
| :-------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :----------------------------------------------------------------------------------------------------------------------- |
| order           | <Anchor label="Object (Order Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor>                             | -      | Order details. The amount field may be used to specify the amount to void, usually the full remaining authorized amount. |
| paymentGateway  | <Anchor label="Object (PaymentGateway Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#payment-gateway-model-used-in-all-apis">Object (PaymentGateway Model)</Anchor> | -      | Payment gateway configuration.                                                                                           |

```json Body Request
{    
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 0.01
    },
    "paymentGateway": {
        "src": "cc"
    }
}
```

## Response Model

Customer unique token created successfully

### Response Model

| Input Parameter | Type         | Max Length | Description                                                                                              |
| :-------------- | :----------- | :--------- | :------------------------------------------------------------------------------------------------------- |
| status          | String       | 100        | `true `if the request was successfully processed (not necessarily authorized, but a link was generated). |
| message         | String       | 100        | A descriptive message regarding the operation.                                                           |
| data.link       | String (URL) | 100        | The payment URL to which the customer must be redirected to complete the authorization.                  |
| data.trackId    | String       | 20         | A unique tracking ID for the authorization session.                                                      |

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
        "updateSessionTokenMitData": null,
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=7618068836316276204807&result=REVERSED&post_date=&tran_id=&ref=019a33decb4ac93ebd92b531c60ecb8e&track_id=019a33de7a051a6979fd488dfc3da0ea&auth=&order_id=019a33decb47ff29650c2370edf59407&requested_order_id=202210101255255144669&refund_order_id=019a33decb47ff29650c2370edf59407&payment_type=card&invoice_id=19124092&transaction_date=2025-10-30 09:10:48&receipt_id=019a33decb47ff29650c2370edf59407"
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

<br />
