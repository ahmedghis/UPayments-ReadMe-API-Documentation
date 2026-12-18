---
title: Check Status
excerpt: Check the status of payments, refunds, deposits and payment buttons.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Use these read-only APIs to confirm what happened to a payment or refund after the customer leaves checkout. Webhooks tell you about changes as they happen; these endpoints let you check at any time.

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) | `GET /get-payment-status/{track_id}` | Get the result of a payment by its track ID. |
| [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) | `GET /check-refund/{order_id}` | Check a single-merchant refund. |
| [Get Multi-merchant Refund Status](https://developers.upayments.com/reference/checkrefundstatus) | `GET /check-refund-status/{order_id}` | Check a multi-merchant refund. |
| [Check Payment Button Availability](https://developers.upayments.com/reference/paymentbuttonavailabilitystatus) | `GET /check-payment-button-status` | Whitelabel only. See which payment options are available right now. |
| [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) | `GET /get-deposit-status/{track_id}` | See whether a payment has been deposited to your bank account. |
| [Fetch Bulk Refund Details](https://developers.upayments.com/reference/fetch-bulk-refund-details) | `POST /fetch-bulk-refund-by-reference` | Get the refunds created by a bulk refund request. |
