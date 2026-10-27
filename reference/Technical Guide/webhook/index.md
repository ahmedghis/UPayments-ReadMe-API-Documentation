---
title: Webhook
excerpt: ''
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
Webhooks (Web Callback) provides payment information to your application in real-time when

- a payment is successful
- a payment fails
- error in payment

Defining Webhook is **mandatory** and can be done using the `notificationUrl` parameter while creating [charge request](https://developers.upayments.com/reference/addcharge). The notification URL will receive the webhook data.

**After Payment**

- Successful transactions will be redirected on `returnUrl `
- All other scenarios like failed or cancelled it will be redirected to  `cancelUrl`.

<Callout icon="far fa-octagon-exclamation" theme="error">
  ### Webhooks vs. Redirection URLs for Backend Updates

  Do not rely on redirection parameters (success/cancel URLs) to update your backend logic. Instead, process payment status exclusively via the server-to-server webhook notifications sent to the notification_url provided by you in your initial request payload.
</Callout>

**Referencing webhook data**

Webhook data can be saved in your database for future reference in the [getpaymentstatus ](https://developers.upayments.com/reference/checkpaymentstatus)API.

`track_id` can be fetched from the `returnUrl`, `cancelUrl`, `notificationUrl `and passed to the [getpaymentstatus ](https://developers.upayments.com/reference/checkpaymentstatus)API to fetch the transaction details at a later point

<Callout icon="👍" theme="okay">
  ### You will get below data after a success or fail payment

  •	auth
  •	gateway_response
  •	gateway_source
  •	invoice_id
  •	isTerminalStatus
  •	order_id
  •	payment_id
  •	payment_method
  •	payment_type
  •	post_date
  •	receipt_id
  •	ref
  •	refund_order_id
  •	requested_order_id
  •	result
  •	track_id
  •	tran_id
  •	transaction_date
  •	trn_udf
</Callout>

<Callout icon="📘" theme="info">
  ### Terminal Webhook Notification

  The system dispatches a webhook to the merchant's notificationUrl/notifyURL when the payment link is expired.<br />The webhook includes the isTerminalStatus: true boolean field indicating no<br />further state transitions will occur.

  {
    "result": "NOT CAPTURED",
    "isTerminalStatus": true,
    "payment_id": "101621057000329981",
    "tran_id": "621059009157123",
    "track_id": "019fae40e18cb133e9ef60fcf15eddfe",
    "order_id": "019fae40e18cb133e9ef60fcf15eddff",
    "transaction_date": "2026-08-31 13:45:12"
  }

  Merchants can safely release inventory or mark orders as cancelled<br />immediately upon receiving "result": "NOT CAPTURED" with "isTerminalStatus": true, rather<br />than waiting indefinitely or polling

  Merchants no longer need to run continuous GET inquiry polling for late captures once<br />isTerminalStatus: true is received.
</Callout>

# Knet webhook example

### Knet Success webhook data

![](https://files.readme.io/d27ccc6-image.png)

### Knet fail/canceled/error transaction webhook data

![](https://files.readme.io/7adc253-image.png)

# Master Card / Visa Card/ Apple Pay / Samsung Pay / Google Pay webhook example

### Master Card / Visa Card/ Apple Pay / Samsung Pay / Google Pay success transaction webhook data

![](https://files.readme.io/e880242-image.png)

### Master Card / Visa Card/ Apple Pay / Samsung Pay / Google Pay fail/canceled/error transaction webhook data

![](https://files.readme.io/99230aa-image.png)