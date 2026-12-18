---
title: Webhook
excerpt: 'How UPayments notifies your notificationUrl about payment results, the body format, fields, terminal status and how to handle duplicates.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
Webhooks (Web Callback) provide payment information to your application in real time when

- a payment is successful
- a payment fails
- error in payment
- a refund is processed (sent to the `notifyUrl` you passed in the refund request)

Defining a webhook is **mandatory** and can be done using the `notificationUrl` parameter while creating a [charge request](https://developers.upayments.com/reference/addcharge). The notification URL will receive the webhook data.

**After Payment**

- Successful transactions will be redirected to `returnUrl `
- All other scenarios, like failed or cancelled, will be redirected to  `cancelUrl`.

<Callout icon="far fa-octagon-exclamation" theme="error">
  ### Webhooks vs. Redirection URLs for Backend Updates

  Do not rely on redirection parameters (success/cancel URLs) to update your backend logic. Instead, process payment status exclusively via the server-to-server webhook notifications sent to the `notificationUrl` provided by you in your initial request payload.

  To ensure security and data integrity, your webhook handler must also:

  - **Verify the signature:** validate the `X-Signature` header as described in [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures), and reject the request if it does not match.
  - **Prevent duplicate processing:** Store each `track_id` + `order_id` pair you process, and ignore a webhook whose pair you have already processed.
</Callout>

**Referencing webhook data**

Webhook data can be saved in your database for future reference in the [getpaymentstatus ](https://developers.upayments.com/reference/checkpaymentstatus)API.

`track_id` can be fetched from the `returnUrl`, `cancelUrl`, `notificationUrl `and passed to the [getpaymentstatus ](https://developers.upayments.com/reference/checkpaymentstatus)API to fetch the transaction details at a later point

### You will get the data below after a successful or failed payment

- auth
- gateway_response
- gateway_source
- invoice_id
- isTerminalStatus
- order_id
- payment_id
- payment_method
- payment_type
- post_date
- receipt_id
- ref
- refund_order_id
- requested_order_id
- result
- track_id
- tran_id
- transaction_date
- trn_udf

## Webhook delivery format

UPayments sends the webhook as an HTTP `POST` to your `notificationUrl`. The body is a raw, URL-encoded string of `key=value` pairs joined with `&` (not JSON). Read the raw body before parsing it, because you need it unchanged to [validate the signature](https://developers.upayments.com/reference/validating-incoming-webhook-signatures).

```text Raw webhook body (example)
payment_id=100634810000011880&result=CANCELED&post_date=&tran_id=&ref=&track_id=01a2745aa38a88a034ff31bb30639a1bv2&auth=&order_id=01a2745aa38a88a034ff31bb30639a1a&requested_order_id=202210101255255144669&refund_order_id=01a2745aa38a88a034ff31bb30639a1a&invoice_id=6135011&payment_type=knet&payment_method=knet&transaction_date=2026-12-14 14:40:39&receipt_id=01a2745aa38a88a034ff31bb30639a1a&gateway_response={"result":"CANCELED","responseCode":null,"gatewayCode":"CANCELED","acquirerCode":null,"acquirerMessage":"CANCELED","gatewayRecommendation":null}&gateway_source=KNET&trn_udf=User define data&isTerminalStatus=0
```

* `isTerminalStatus` is sent as `1` (terminal) or `0` (not terminal). The Get Payment Status API returns the same flag as `true` or `false`.
* `gateway_response` is a JSON string inside the body.
* **No retries:** UPayments does not resend a webhook that fails. If you don't receive one, call [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) to get the current status.
* The webhook status always matches what Get Payment Status returns, unless the status has changed since the webhook was sent.

## Terminal status (`isTerminalStatus`)

`isTerminalStatus` tells you that the transaction will not change any more, so you can stop polling and safely update the order.

| Situation | `isTerminalStatus` |
| :--- | :--- |
| `result` is `CAPTURED` | `1` / `true` |
| The payment was refunded | `1` / `true` |
| The payment link expired (sent with `result` = `NOT CAPTURED`) | `1` / `true` |
| **Whitelabel KNET**, any result | `1` / `true`. A KNET payment link can be opened only once, so every KNET result is final. |
| Any other result | `0` / `false`. The customer may still complete the payment. |

When you receive a terminal `NOT CAPTURED` (for example after the link expires), you can release inventory or cancel the order right away instead of polling.

# Webhook examples

![](https://files.readme.io/746fb0835c6c69587b4f65baa60480adac10d9b188e46f283f71fb15a574319d-image.png)

![](https://files.readme.io/df005557bf9ba88434def5ef04134d7cfd994e224aed9c0e52ee9cde02e6aca3-Screenshot_2026-12-02_120501.png)

![](https://files.readme.io/9a092147b59716ba7b80fb2cd70ae2627a4b9c7651d3dbbdb8e3e0aa8396e546-Screenshot_2026-12-02_120526.png)
