---
api:
  file: upayments-api.json
  operationId: authorize
hidden: false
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

The request is a POST request with the following parameters:

| Input Parameter              | Type                                                                                                                                                                   | Length | Description                                                                                                                                                                                                                                                                                                                                                                                                                       |
| :--------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| products                     | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#product-model-used-in-authorize-api">Array of Products (Product Model)</Anchor> | \-     | Details of the items being purchased.                                                                                                                                                                                                                                                                                                                                                                                             |
| order                        | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor>                     | \-     | Order details including amount and currency for authorization.                                                                                                                                                                                                                                                                                                                                                                    |
| paymentGateway               | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#payment-gateway-model-used-in-all-apis">Object (PaymentGateway Model)</Anchor>  | \-     | Payment gateway configuration. Required with a whitelabel API key; omit it with a non-whitelabel key to use the UPayments hosted page. `create-invoice` is not supported.                                                                                                                                                                                                                                                                                                                                                                                                    |
| language                     | String                                                                                                                                                                 | 2      | Preferred language for the payment page (e.g., "en").                                                                                                                                                                                                                                                                                                                                                                             |
| reference.id                 | String                                                                                                                                                                 | 35     | Unique reference ID for the specific authorization request.                                                                                                                                                                                                                                                                                                                                                                       |
| customer                     | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#customer-model">Object (Customer Model)</Anchor>                                | \-     | Customer contact and identifier information.                                                                                                                                                                                                                                                                                                                                                                                      |
| returnUrl                    | String (URL)                                                                                                                                                           | 250    | URL to redirect to upon successful payment completion.                                                                                                                                                                                                                                                                                                                                                                            |
| cancelUrl                    | String (URL)                                                                                                                                                           | 250    | URL to redirect to if the customer cancels the payment.                                                                                                                                                                                                                                                                                                                                                                           |
| notificationUrl              | String (URL)                                                                                                                                                           | 250    | Merchant endpoint for receiving asynchronous status updates (webhook).                                                                                                                                                                                                                                                                                                                                                            |
| tokens.customerUniqueToken   | Integer, optional | 8–18 | Customer unique token. Send it to show saved cards and let the customer save a card. See [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken). |
| AuthorizationExpiryInMinutes | integer, optional                                                                                                                                                      |        | If you want to set the expiration for the Authorization transaction, you need to set this parameter value in minutes.<br />Must be a positive integer greater than 0 and less than 1440 min (24 hours) for KNET and less than 10080 min (7 days) for cc. Defaults to 24 hours for KNET and 7 days for CC if omitted.<br />The duration (in minutes) after which the authorization transaction will automatically be fully voided. |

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
        "uniqueId": "2129879243767881",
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
        "link": "https://sandboxapi.upayments.com/merchant/?session_id=20250815013010856737489181515769970363960300194",
        "trackId": "019a338a6f59089a392ac76862130dbf"
    }
}
```

<Callout icon="⚠️" theme="warn">
  ### Authorization hold periods vary by payment method

  Credit Card: 7 days

  KNET: 24 hours

  If the transaction is not captured or voided within the hold window, card and wallet holds are released and KNET payments are refunded automatically. See [How Authorization Works](https://developers.upayments.com/reference/authorization#how-authorization-works).
</Callout>
