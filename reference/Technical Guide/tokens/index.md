---
title: Tokens
excerpt: Create the customer unique token used to save and reuse cards.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

A **customer unique token** (8–18 digits) identifies one of your customers to UPayments. Saved cards belong to this token, so create it once per customer and store it.

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken) | `POST /create-customer-unique-token` | Register a token for a customer. |

## Where the token is used

* [Add Card](https://developers.upayments.com/reference/addcard) and [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards)
* `tokens.customerUniqueToken` in [Make Charge](https://developers.upayments.com/reference/addcharge) and [Authorize](https://developers.upayments.com/reference/authorize)
* `customer.uniqueToken` in [Auto Deduct](https://developers.upayments.com/reference/autodeduct)
