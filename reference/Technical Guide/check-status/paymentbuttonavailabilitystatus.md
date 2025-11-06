---
title: Check Payment Button Availability
excerpt: >-
  The rate-limited Check Payment Button Availability endpoint provides
  whitelabel API users with the current status of all enabled payment options.
api:
  file: sandbox-api-base-url.json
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
The Check Payment Button Availability endpoint provides the current status of enabled payment options (e.g., KNET, Credit Cards, Samsung Pay, Apple Pay, Apple Pay Knet, Google Pay) for a specific payment button. This is particularly useful for whitelabel API users who need to reflect the active payment methods directly within their application's UI.

> ❗️ Rate Limiting
> 
> This endpoint is rate-limited to 1 request per minute. Exceeding this limit will result in your API client being blocked.

> 📘 Note: To enable or disable specific payment methods, users must configure these settings directly within their UPay web or mobile application; this API only provides their current status.