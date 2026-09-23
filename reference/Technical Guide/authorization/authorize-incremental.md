---
api:
  file: sandbox-api-base-urlV2.2.json
  operationId: post_authorize-order-id-authorize-incremental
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

| Input Parameter | Type                                                                                                                                               | Length | Description                                                    |
| :-------------- | :------------------------------------------------------------------------------------------------------------------------------------------------- | :----- | :------------------------------------------------------------- |
| order           | <Anchor target="_blank" href="https://developers.upayments.com/reference/authorization#order-model-used-in-all-apis">Object (Order Model)</Anchor> | \-     | Order details including amount and currency for authorization. |

```json Body Request
{
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 5
    }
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

  If the transaction is not captured or settled within the hold window, the full authorization amount is automatically refunded.
</Callout>
