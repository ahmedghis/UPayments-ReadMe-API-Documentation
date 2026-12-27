---
title: Check Payment Button Availability
excerpt: >-
  The rate-limited Check Payment Button Availability endpoint provides
  whitelabel API users with the current status of all enabled payment options.
api:
  file: upayments-api.json
  operationId: paymentbuttonavailabilitystatus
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

The Check Payment Button Availability endpoint provides the current status of enabled payment options (e.g., KNET, Credit Cards, Samsung Pay, Apple Pay, Apple Pay Knet, Google Pay) for a specific payment button. This is particularly useful for whitelabel API users who need to reflect the active payment methods directly within their application's UI.

> ❗️ Rate Limiting
>
> This endpoint is rate-limited to 800 requests per minute, the same as the other APIs. Exceeding this limit will result in your API client being blocked.

## Enable or disable payment methods

This API only returns the current status. You can always enable or disable the payment methods from the [UPayments Dashboard](https://my.upayments.com/account/payment-methods): go to **Account** → **Payment Methods** → **Payment Gateway**, switch each method on or off, then select **Save Settings**.

![UPayments Dashboard: Account, then Payment Methods, then the Payment Gateway tab with a switch for each payment method](https://raw.githubusercontent.com/ahmedghis/UPayments-ReadMe-API-Documentation/v2.0/.github/assets/dashboard-payment-methods.png)