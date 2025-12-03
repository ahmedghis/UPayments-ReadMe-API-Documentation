---
title: Authorize
excerpt: >-
  The Authorize API is used to reserve a specified amount of funds on the
  customer's payment method. It returns a payment link for the customer to
  complete the card details and confirms the authorization request.
api:
  file: sandbox-api-base-urlV2.2.json
  operationId: post_authorize
deprecated: false
hidden: true
link:
  new_tab: false
metadata:
  robots: index
next:
  pages:
    - slug: capture
      title: Capture
      type: endpoint
    - slug: void
      title: Void
      type: endpoint
---
## Request Model

The request is a POST request with the following parameters:

| Input Parameter | Type                                                                                                                                                                                                             | Length | Description                                                            |
| :-------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :--------------------------------------------------------------------- |
| products        | <Anchor label="Array of Products (Product Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#product-model-used-in-authorize-api">Array of Products (Product Model)</Anchor> | -      | Details of the items being purchased.                                  |
| order           | <Anchor label="Object (Order Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor>                                  | -      | Order details including amount and currency for authorization.         |
| paymentGateway  | <Anchor label="Object (PaymentGateway Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#payment-gateway-model-used-in-all-apis">Object (PaymentGateway Model)</Anchor>      | -      | Payment gateway configuration.                                         |
| language        | String                                                                                                                                                                                                           | 5      | Preferred language for the payment page (e.g., "en").                  |
| reference.id    | String                                                                                                                                                                                                           | 50     | Unique reference ID for the specific authorization request.            |
| customer        | <Anchor label="Object (Customer Model)" target="_blank" href="https://developers.upayments.com/reference/authorization#customer-model">Object (Customer Model)</Anchor>                                          | -      | Customer contact and identifier information.                           |
| returnUrl       | String (URL)                                                                                                                                                                                                     | 255    | URL to redirect to upon successful payment completion.                 |
| cancelUrl       | String (URL)                                                                                                                                                                                                     | 255    | URL to redirect to if the customer cancels the payment.                |
| notificationUrl | String (URL)                                                                                                                                                                                                     | 255    | Merchant endpoint for receiving asynchronous status updates (webhook). |

```json Body Request
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Easy-Switch for Up to 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 0.005,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "2.4GHz Wireless, Blue Grey",
            "price": 0.005,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 65
    },
    "paymentGateway": {
        "src": "cc"
    },
    "language" : "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "Juliette Bonilla",
        "email": "juliette.bonilla@upayments.com",
        "mobile": "+96566336537"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216"
}
```

## Response Model

Customer unique token created successfully

### Response Model

| Input Parameter | Type         | Max Length | Description                                                                                              |
| :-------------- | :----------- | :--------- | :------------------------------------------------------------------------------------------------------- |
| status          | Boolean      | 100        | `true `if the request was successfully processed (not necessarily authorized, but a link was generated). |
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
