---
title: Whitelabel & Non-Whitelabel
excerpt: >-
  Gain flexibility to integrate payment methods seamlessly into any platform,
  website, or application. This includes support for displaying Apple Pay,
  Google Pay, and Samsung Pay options directly on your checkout page.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Whitelabel & Non-Whitelabel Integration

UInterface offers two integration modes. Both support KNET, credit cards, Apple Pay, Google Pay and Samsung Pay. One API Key works in one mode only.

| Mode | Hosted by UPayments | Custom checkout | New payment methods | Developer effort | Details |
| :--- | :------------------ | :-------------- | :------------------ | :--------------- | :------ |
| **Non-whitelabel** | ✅ Yes | ❌ No | Appear automatically | 🟢 Minimal | [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel) |
| **Whitelabel** | ❌ No | ✅ Yes | Added by you | 🟠 Moderate | [Whitelabel](https://developers.upayments.com/reference/whitelabel) |

## 🧭 Non-whitelabel

Customers are redirected to a payment page **hosted by UPayments**, which shows every payment method enabled for your account. No frontend work is needed, and new payment methods appear without API changes. Request fields, examples and the `track_id` rules: [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel).

![Non-Whitelabel Example](https://files.readme.io/a73fe3f-image.png)

![Payment Methods UI](https://files.readme.io/bd767d6-image.png)

## 🎨 Whitelabel

You show the payment options on your own page and send the chosen method in `paymentGateway.src`, for a fully branded checkout with fewer redirects. Whitelabel is enabled by your UPayments Account Manager. Request fields, examples and keeping your options in sync with the Dashboard: [Whitelabel](https://developers.upayments.com/reference/whitelabel).

![Whitelabel UI Preview](https://files.readme.io/93178e2-image.png)

![Whitelabel Configuration](https://files.readme.io/234b4f9-image.png)
