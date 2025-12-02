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

| Input Parameter | Type         | Max Length | Description                                                                                              |
| :-------------- | :----------- | :--------- | :------------------------------------------------------------------------------------------------------- |
| status          | String       | 100        | `true `if the request was successfully processed (not necessarily authorized, but a link was generated). |
| message         | String       | 100        | A descriptive message regarding the operation.                                                           |
| data.link       | String (URL) | 100        | The payment URL to which the customer must be redirected to complete the authorization.                  |
| data.trackId    | String       | 20         | A unique tracking ID for the authorization session.                                                      |

```json Response
{
    "status": true,
    "message": "Payment link generated successfully",
    "data": {
        "link": "https://dev-apiv2.upayments.com/merchant/?session_id=20250815013010856737489181515769970363960300194",
        "trackId": "019a338a6f59089a392ac76862130dbf"
    }
}
```
