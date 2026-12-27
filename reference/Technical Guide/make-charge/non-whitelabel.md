---
title: Non-Whitelabel
excerpt: 'Send customers to the UPayments hosted payment page, which shows every enabled payment method.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

## Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

The Non-Whitelabel Charge API enables merchants to accept online payments through a fully hosted checkout page provided by UPayments. Instead of building and maintaining your own payment interface, you simply create a payment request through the API and redirect customers to a secure UPayments-hosted checkout. This approach offers the fastest and simplest way to integrate payments, with no frontend UI work required.

Using this API, you can generate payment links, define order and customer details, configure return and cancel URLs, and let UPayments handle the rest — including payment processing, UI updates, and support for available payment methods. The Non-Whitelabel API is ideal for businesses that want a quick, low-maintenance integration with a reliable, ready-made checkout experience.

## Good to know

* The hosted page shows every payment method enabled for your account. Enable or disable them in the UPayments Dashboard, under **Account** → **Payment Methods** → **Payment Gateway**; see [Payment Methods Toggle](https://developers.upayments.com/reference/payment-methods).
* No `paymentGateway` is needed in the request.
* The `track_id` is created **only when the customer selects a payment method** on the hosted page. You receive it in the [webhook](https://developers.upayments.com/reference/webhook) and in the `returnUrl` / `cancelUrl` query string.
* If the payment is interrupted (for example the browser is closed), you still receive a webhook with the result.
* One API Key is either whitelabel or non-whitelabel. For your own checkout, see [Whitelabel](https://developers.upayments.com/reference/whitelabel).

## Non-Whitelabel Request Model

```json Charge request
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10.00,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10.00,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20.00
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "922337203685475580",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216",
    "customerExtraData": "User define data"
}
```

## Non-Whitelabel Response Model

```json Charge response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "link": "https://sandbox.upayments.com?session_id=20251442102206382544571760582281960955134864516"
    }
}
```

***
