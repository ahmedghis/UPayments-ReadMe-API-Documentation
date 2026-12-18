---
title: 'Multi-merchant Refunds'
excerpt: Create and cancel refunds for multi-merchant payments.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Refunds for payments split between sub-merchants.

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Create Refund](https://developers.upayments.com/reference/multi-merchant-refund) | `POST /create-multivendor-refund` | Refund a multi-merchant payment. This is done in 2 steps. |
| [Delete Refund](https://developers.upayments.com/reference/delete-multi-merchant-refund) | `POST /delete-multivendor-refund` | Cancel a refund while its status is still **initiated**. |

Check progress with [Get Multi-merchant Refund Status](https://developers.upayments.com/reference/checkrefundstatus).
