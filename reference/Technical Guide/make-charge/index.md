---
title: Initiate Payment
excerpt: Create a payment and get a payment link or charge the customer directly.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Initiate Payment covers every way to start a payment with `POST /charge`. Pick the page that matches your integration:

| Page | Endpoint | Use it to |
| :--- | :------- | :-------- |
| [Make Charge](https://developers.upayments.com/reference/addcharge) | `POST /charge` | Full field reference for the charge request. |
| [Whitelabel](https://developers.upayments.com/reference/whitelabel) | `POST /charge` | Use your own checkout and send the payment source (`paymentGateway.src`) yourself. |
| [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel) | `POST /charge` | Send the customer to the UPayments hosted checkout page. |
| [With Retrieving Saved Cards](https://developers.upayments.com/reference/retrieve-saved-cards) | `POST /charge` | Show the customer their saved cards while starting a payment. |
| [Multi-merchant](https://developers.upayments.com/reference/multi-merchant-api) | `POST /charge` | Split one payment between sub-merchants with `extraMerchantData`. |
| [Create Invoice](https://developers.upayments.com/reference/create-invoice) | `POST /charge` | Send an invoice link by email, SMS or both (`paymentGateway.src` = `create-invoice`). |

## Which one do I need?

* Your API key is either **whitelabel** or **non-whitelabel**; one key can't do both. `paymentGateway` is mandatory only for whitelabel and Create Invoice.
* `extraMerchantData` is mandatory only for multi-merchant payments.
* To hold funds now and charge later, use [Authorization](https://developers.upayments.com/reference/authorization) instead.
