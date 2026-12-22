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

## Enable Auto Deduction

Auto Deduction is not active by default. To enable it for your merchant account:

1. Download <Anchor target="_blank" href="https://docs-prv.pcisecuritystandards.org/SAQ%20%28Assessment%29/SAQ/PCI-DSS-v4_0_1-SAQ-A-r1.pdf">SAQ A for PCI DSS v4.0.1 (PDF)</Anchor>, the PCI DSS Self-Assessment Questionnaire A, and fill it in. If the <Anchor target="_blank" href="https://www.pcisecuritystandards.org/document_library/">PCI SSC document library</Anchor> lists a newer version, use that one.
2. Contact your UPayments Account Manager, ask for Auto Deduction, and share the completed SAQ A for PCI compliance.

Until it is enabled, the API returns: `"Auto deduct is disabled for your account, Kindly contact support."`

## Before you start

* The customer must have a card saved against their **customer unique token**. See [Cards](https://developers.upayments.com/reference/cards) and [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).
* Get the card token from [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards).
* Unlike the other APIs, the `customer` object is **mandatory** here.