---
excerpt: ''
api:
  file: upayment-api-documentation-6.json
  operationId: checkPaymentStatus
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Overview

This API is designed for checking the status of a previously generated transaction. Its primary function is to update the transaction details from the client's side. However, due to rate limiting, clients are restricted to a maximum of 30 requests per minute. If this limit is exceeded, the client will be blocked from making further requests.

`track_id` can be fetched from the `returnUrl`, `cancelUrl`, [notificationUrl](https://developers.upayments.com/reference/webhook)

<Callout icon="📘" theme="info">
  ### Request Header

  Add "Authorization": "Bearer {Token}" to the request header.
</Callout>

# Checking Payment Status for 'create-invoice' API

For Create-invoice API, Invoice ID is received in the '[create-invoice](https://developers.upayments.com/reference/create-invoice)' response.

The Invoice ID can be passed with get-payment-status to fetch all the transaction details:

**Example**

```html get-payment-status of an Invoice
<https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice_id=48avAzbeLV>
```

<br />
