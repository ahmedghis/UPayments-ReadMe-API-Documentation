---
title: Auto Deduction
excerpt: Charge a saved card without the customer, for recurring and on-demand billing.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Auto Deduction charges a customer's saved card without sending them to a checkout page. Use it for subscriptions, instalments and other charges the customer has already agreed to.

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Create Auto Deduct Request](https://developers.upayments.com/reference/autodeduct) | `POST /auto-deduct` | Charge a saved card using the customer unique token and card token. |

## Before you start

* The customer must have a card saved against their **customer unique token**. See [Cards](https://developers.upayments.com/reference/cards) and [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).
* Get the card token from [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards).
* Unlike the other APIs, the `customer` object is **mandatory** here.
