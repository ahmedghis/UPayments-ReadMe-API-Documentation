---
title: Native Apple Pay Go-Live Guide
excerpt: >-
  Follow the steps below to integrate, exchange certificates, test, and go live
  with Native Apple Pay (iOS).
deprecated: false
hidden: false
metadata:
  robots: index
---
### 1. iOS Integration

1. Complete the [Native iOS Integration](https://developers.upayments.com/reference/native-ios-integration) steps on your side (see also the [uInterface-iOS documentation](https://github.com/upaymentskwt/uInterface-iOS)).
2. Once your integration is ready, notify our team so we can schedule a certificate exchange and testing session.

### 2. Certificate Exchange Session

We will schedule a call to complete the **Payment Processing Certificate** exchange for your Native Apple Pay iOS app:

* **You (the merchant)** will share the following details with us:
  * **Business name:** `[MerchantBusinessName]`
  * **UPayments merchant ID:** `[Merchant ID]`
  * **Apple Merchant ID:** `merchant.com.[MerchantBusinessName]`
  * **Apple Developer Team ID:** for example, `8PXXXXXXWM`
* **UPayments** will generate the private key and create the `.csr` file using your business name.
* **You (the merchant)** will upload the `.csr` file to your Apple **Payment Processing Certificate**, then download and share `apple_pay.cer`.
* **UPayments** will upload the `.cer` file to the portal and complete the server configuration.

### 3. Production Testing

> **Note:** Native Apple Pay testing is **not available on Sandbox**.

* Together, we will run a live test transaction in **Production** for a minimal amount (such as **100 fils**) to verify that everything works as expected.

### 4. Go Live

* Once the test transaction is confirmed successful, your Native Apple Pay integration is ready to go live.