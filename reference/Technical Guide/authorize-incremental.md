---
api:
  file: sandbox-api-base-urlV2.2.json
  operationId: post_authorize-order-id-authorize-incremental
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

| Input Parameter | Type    | Max Length | Description                                                                                              |
| :-------------- | :------ | :--------- | :------------------------------------------------------------------------------------------------------- |
| status          | Boolean | 100        | `true `if the request was successfully processed (not necessarily authorized, but a link was generated). |
| message         | String  | 100        | A descriptive message regarding the operation.                                                           |
| data            | Object  | \-         | Object contains the Authorize incremental status, total amount, and redirect_url                         |

```json Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "payMit": {
            "result": "SUCCESS",
            "order": {
                "status": "AUTHORIZED"
            },
            "totalAmount": 15
        },
        "updateSessionTokenMitData": null,
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=7901427333626067804806&result=AUTHORIZED&post_date=&tran_id=&ref=01a0ccd23b296daec513c5b83626c6de&track_id=01a0ccd1f4bfa5f7338b710cebc95c00&auth=&order_id=01a0ccd23b2692951a5644e82a7910ba&requested_order_id=202210101255255144669&refund_order_id=01a0ccd23b2692951a5644e82a7910ba&payment_type=card&invoice_id=6120134&transaction_date=2026-09-23 08:09:52&receipt_id=01a0ccd23b2692951a5644e82a7910ba"
        }
    }
}
```

<Callout icon="⚠️" theme="warn">
  ### Authorization hold periods vary by payment method

  Credit Card: 7 days

  KNET: 24 hours

  If the transaction is not captured or settled within the hold window, the full authorization amount is automatically refunded.
</Callout>