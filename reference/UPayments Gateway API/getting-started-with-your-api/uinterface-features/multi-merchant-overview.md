---
title: Multi-merchant
excerpt: >-
  Merchants who manage multiple sub-merchants can streamline payments using
  UPay’s charge API and passing Multi-merchant parameter. This feature allows a
  single payment request to handle payments across multiple sub-merchants.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Multi-Merchant API

Split one customer payment between several sub-merchants with a single charge request. It is built for marketplaces, aggregators and platforms.

* **One charge** pays several sub-merchants: each sub-merchant's share is set in the `extraMerchantData` array of [Make Charge](https://developers.upayments.com/reference/addcharge).
* **Your commission per sub-merchant**, set separately for KNET and for cards (fixed or percentage).
* **Direct settlement:** each sub-merchant's share is deposited to its own IBAN.
* Works with KNET, Visa, Mastercard, Apple Pay, Samsung Pay and Google Pay.

For example, a 75 KWD order can send 50 KWD to Merchant A and 25 KWD to Merchant B, with your commission taken from each.

## Before you start

1. Complete and verify your business profile in **My Account** in the UPayments Dashboard.
2. Ask [support@upayments.com](mailto:support@upayments.com) to enable Multi-merchant on your account.

## Next steps

* Fields, rules and examples: [Multi-merchant Payment](https://developers.upayments.com/reference/multi-merchant-api)
* Splitting at capture time: [Authorization](https://developers.upayments.com/reference/authorization)
* Refunds: [Multi-merchant Refunds](https://developers.upayments.com/reference/multi-merchant)
