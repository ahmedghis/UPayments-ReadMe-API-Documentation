---
title: Capture
excerpt: >-
  The Charge API with operationType: "capture" is used to capture funds
  previously reserved by an authorization. The captured amount can be equal to
  or less than the authorized amount.
api:
  file: sandbox-api-base-url.json
  operationId: get_new-endpoint-1
deprecated: false
hidden: true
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
## Request Model

The request is a POST request with the following parameters:

| Input Parameter | Type                                                                                                                                                                                                        | Length | Description                                                             |
| :-------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :---------------------------------------------------------------------- |
| order           | <Anchor label="Object (Order Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor>                             | -      | Order details, where the amount represents the specific capture amount. |
| operationType   | String                                                                                                                                                                                                      | 20     | Must be set to "capture".                                               |
| authorizeId     | String                                                                                                                                                                                                      | 100    | The unique ID of the authorized transaction to be captured.             |
| paymentGateway  | <Anchor label="Object (PaymentGateway Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#payment-gateway-model-used-in-all-apis">Object (PaymentGateway Model)</Anchor> | -      | Payment gateway configuration.                                          |

```json Body Request
{
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 19
    },
    "operationType":"capture",
    "authorizeId":"019a2ebf636ce2eb23e007326c764d00",
    "paymentGateway": {
        "src": "cc"
    }
}
```

## Response Model

Customer unique token created successfully

### Response Model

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
        "updateSessionTokenMitData": null,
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