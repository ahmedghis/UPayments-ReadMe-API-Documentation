---
title: 'Single-merchant Refunds'
excerpt: Create and cancel refunds for single-merchant payments.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Refunds for payments made to one merchant.

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Create Refund](https://developers.upayments.com/reference/refund) | `POST /create-refund` | Refund a payment by its order ID. |
| [Delete Refund (Cancel Refund)](https://developers.upayments.com/reference/delete-refund) | `POST /delete-refund` | Cancel a refund by its order ID. |

Check progress with [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund). To refund many payments that share one reference, use [Bulk Refund by Reference API](https://developers.upayments.com/reference/bulk-refund-by-reference-api).
