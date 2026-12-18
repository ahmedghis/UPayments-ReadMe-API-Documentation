---
title: Welcome
excerpt: >-
  Welcome to the UPayments Gateway API, This API, powered by UInterfaceV2, lets
  you easily add secure payment processing to your e-commerce store, web, or
  mobile application.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Welcome to UInterface API

Integrate secure, seamless, and fast payment experiences into your website, app, or ecommerce store using the **UPayments Payment Gateway**, powered by **UInterfaceV2**.

Whether you're building on web or mobile, our API is designed to get you up and running quickly—with robust tools, modern features, and full support for Kuwait’s most trusted payment methods.

***

### What is UInterfaceV2?

**UInterfaceV2** is the next-generation payment gateway API by [UPayments](https://upayments.com/), built for simplicity, scalability, and security.

As a **licensed financial services provider regulated by the Central Bank of Kuwait**, UPayments ensures that every transaction you process is backed by industry-grade reliability and security.

***

### Accepted Payment Methods

UInterface supports a broad range of local and international payment options, including:

* **KNET** (Kuwait debit cards)  
* **Credit Cards** (Visa, Mastercard, etc.)  
* **Apple Pay**  
* **Google Pay**  
* **Samsung Pay**

Your customers can pay the way they prefer—with confidence and ease.

***

## How It Works: The Payment Flow

Integrating payment functionality is more than just capturing money—it's about ensuring trust, speed, and smooth operation. Here’s a simplified look at how transactions are processed:

#### 1. Initiation

* Your customer starts the payment journey and selects a payment method.
* You call the [Add Charge](https://developers.upayments.com/reference/addcharge) endpoint to create a payment request.

#### 2. Processing

**a. Encryption & Transmission**\
Payment details are securely encrypted and transmitted to our gateway for processing.

**b. Authorization Flow**  

* The acquiring bank routes the request through the card network.
* The issuing bank verifies the account and either approves or declines the transaction.
* This response flows back through the network to you.

#### 3. Transaction Response

* If the transaction is successful, your customer is redirected to the `returnUrl` you provided.
* If the transaction fails, is canceled, or remains pending, the customer is redirected to your `cancelUrl`.

<Callout icon="💡" theme="default">
  ### **Tip:** For the most reliable updates, implement a [Webhook](https://developers.upayments.com/reference/webhook) to receive real-time server-to-server payment status notifications.
</Callout>

#### 4. Verifying Status

In case of network issues or redirect failures, use the [Check Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) endpoint to verify the outcome at any time.

***

## Beyond Payments

UInterfaceV2 goes beyond basic payments, offering tools that help you manage post-payment actions and streamline customer experiences.

### 💸 Refunds & Settlements

* Use the [Refund](https://developers.upayments.com/reference/refund) endpoint to issue full or partial refunds.
* Funds are typically settled to your merchant bank account by the **next business day**.

### 🔐 Card Tokenization & Saved Cards

Allow returning customers to check out faster with saved payment methods:

* [Create Customer Token](https://developers.upayments.com/reference/createcustomeruniquetoken)
* [Add Card to Token](https://developers.upayments.com/reference/addcard)
* [Retrieve Saved Cards](https://developers.upayments.com/reference/retrievecustomercards)

### 🧾 More API Capabilities

* **[Multi-merchant API](https://developers.upayments.com/reference/multi-merchant-api)** — Perfect for marketplaces and platforms managing multiple merchants.
* **[Create Invoice or Payment Link](https://developers.upayments.com/reference/create-invoice)** — Easily generate one-time payment links.

***

## Get Started

New to UPayments? Follow the [Getting Started Guide](https://developers.upayments.com/reference/getting-started-guide) from sandbox keys to production, step by step. To find any page quickly, use the [Documentation Index](https://developers.upayments.com/reference/documentation-index).

#### 🚧 Test Environment

Set up and explore our sandbox environment:\
👉 [Test Environment Checklist](https://developers.upayments.com/reference/test-environment-details)

#### 🚀 Production Access

To access your production API token:

* Contact us at [support@upayments.com](mailto:support@upayments.com) or call +965 1809888
* Or retrieve it from your Merchant Dashboard:

  1. [Login](https://my.upayments.com/auth/login) to your UPayments account  
  2. Open **Payment Gateway Details** in the side menu ([Payment Gateway Details](https://my.upayments.com/api-service/plans))  
  3. Copy your credentials from the **Merchant API Detail** section: **Non-whitelabeled API Key**, **Whitelabeled API Key** and **Secret Key (HMAC)**  

![API Access Screenshot](https://files.readme.io/3f25fed082fffd1c486c4fce49c6cd1b93cba429c60f780a250f79521a5264de-my.upayments.com_api-service_plans.png)

<br />

> 📘
