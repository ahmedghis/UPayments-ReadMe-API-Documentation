---
title: Cards
excerpt: Save customer cards and list them for faster checkout.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Use the Cards APIs to save a customer's credit or debit card and fetch the cards saved for that customer. Every saved card belongs to a **customer unique token**, so create one first with [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Add Card](https://developers.upayments.com/reference/addcard) | `POST /add-card` | Send the customer to a secure page to save a new card against their token. |
| [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards) | `POST /retrieve-customer-cards` | List the cards saved for a customer unique token. |

## Typical flow

1. Create a customer unique token (8–18 digits) and store it with your customer record.
2. Save a card with **Add Card**, or pass `isSaveCard: true` with the token when you call [Make Charge](https://developers.upayments.com/reference/addcharge).
3. Call **Retrieve Cards** to show saved cards, or charge a saved card later with [Auto Deduct](https://developers.upayments.com/reference/autodeduct).
