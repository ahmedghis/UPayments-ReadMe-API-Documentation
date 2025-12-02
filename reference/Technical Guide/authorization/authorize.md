---
title: Authorize
excerpt: >-
  The /authorize API is used to reserve a specified amount of funds on the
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
---
## Request Model

The request is a POST request with the following parameters:

| Input Parameter | Type                          | Length | Description                                                            |
| :-------------- | :---------------------------- | :----- | :--------------------------------------------------------------------- |
| products        | Array of Products             | -      | Details of the items being purchased.                                  |
| order           | Object (Order Model)          | -      | Order details including amount and currency for authorization.         |
| paymentGateway  | Object (PaymentGateway Model) | -      | Payment gateway configuration.                                         |
| language        | String                        | 5      | Preferred language for the payment page (e.g., "en").                  |
| reference.id    | String                        | 50     | Unique reference ID for the specific authorization request.            |
| customer        | Object (Customer Model)       | -      | Customer contact and identifier information.                           |
| returnUrl       | String (URL)                  | 255    | URL to redirect to upon successful payment completion.                 |
| cancelUrl       | String (URL)                  | 255    | URL to redirect to if the customer cancels the payment.                |
| notificationUrl | String (URL)                  | 255    | Merchant endpoint for receiving asynchronous status updates (webhook). |

<br />

### Customer Model

| Input Parameter | Type   | Max Length | Description                                           |
| :-------------- | :----- | :--------- | :---------------------------------------------------- |
| uniqueId        | String | 100        | Unique identifier for the customer.                   |
| name            | String | 100        | Customer's full name.                                 |
| email           | String | 100        | Customer's email address.                             |
| mobile          | String | 20         | Customer's mobile number, including the country code. |

```json Create Token Request
{
    "customerUniqueToken":9904917379121
}
```

## Response Model

Customer unique token created successfully

```json
{
  "status": true,
  "message": "Customer unique token created successfully",
  "data": {
    "customerUniqueToken": 9904917379121
  }
}
```

> 📘 Try it now by editing the Body Params section
>
> Change values and click "Try It!" in the editor
