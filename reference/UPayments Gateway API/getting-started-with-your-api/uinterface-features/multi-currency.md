---
title: Multi-Currency
excerpt: 'Accept payments in several currencies by setting order.currency in the charge request.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Multi-Currency Support

UInterfaceV2 enables you to accept payments in multiple currencies—making it easier to serve international customers and expand your business across borders.

To use multi-currency support, simply pass the desired currency code via the `order.currency` parameter when creating a [charge request](https://developers.upayments.com/reference/addcharge).

***

## 🌍 Supported Currency Codes

UInterfaceV2 currently supports the following ISO currency codes:

```json
KWD, SAR, USD, BHD, EUR, OMR, QAR, AED, INR, GBP, JOD
```

## How currency conversion works

* You can create payment links in any supported currency.
* When the customer pays, the amount is converted to **KWD** and the customer is charged in KWD.
* The merchant is paid in **KWD** on the next business day (T+1).
* **Example (whitelabel KNET):** If you create a charge for **20 USD**, the customer is sent straight to the KNET page, which shows the KWD equivalent (about **6.100 KWD**).

📩 Need multi-currency enabled?  
Contact [support@upayments.com](mailto:support@upayments.com) to activate this feature for your account.

## 💡 Example: Multi-Currency Charge Request

Here’s a sample request to charge a customer in USD:

```json Passing multi-currency in charge request
{
  "products": [
    {
      "name": "Logitech K380",
      "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
      "price": 10,
      "quantity": 1
    },
    {
      "name": "Logitech M171 Wireless Optical Mouse",
      "description": "Logitech M171 Wireless Optical Mouse (2.4GHz Wireless, Blue Grey)",
      "price": 10,
      "quantity": 1
    }
  ],
  "order": {
    "id": "202210101255255144669",
    "reference": "11111991",
    "description": "Purchase order received for Logitech K380 Keyboard",
    "currency": "USD", // Pass your preferred currency here
    "amount": 20
  },
  "language": "en",
  "paymentGateway": {
    "src": "knet"
  },
  "tokens": {
    "customerUniqueToken": 90908986
  },
  "reference": {
    "id": "202210101202210101"
  },
  "customer": {
    "uniqueId": "2129879kjbljg767881",
    "name": "John Smith",
    "email": "john.smith@upayments.com",
    "mobile": "+96512345678"
  },
  "returnUrl": "https://success.com",
  "cancelUrl": "https://error.com",
  "notificationUrl": "https://callback.com"
}
```
