---
title: Frequently Asked Questions (FAQ)
excerpt: >-
  This page answers common questions about integrating and operating the
  UPayments payment gateway, including account activation and API keys,
  authentication, the payment page and payment links, payment status and
  webhooks, declines, refunds, multi-merchant payments, saved cards, plugins,
  and how to get support.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Frequently Asked Questions (FAQ)

## Table of Contents

- [Merchant ID and API Credentials](#merchant-id-and-api-credentials)
- [Account Activation and API Keys](#account-activation-and-api-keys)
- [Whitelabel API](#whitelabel-api)
- [Non-Whitelabel API](#non-whitelabel-api)
- [Return URLs and Cancel URLs](#return-urls-and-cancel-urls)
- [Payment Page and Payment Links](#payment-page-and-payment-links)
- [Multi-Merchant API](#multi-merchant-api)
- [Checking Payment Status and Webhooks](#checking-payment-status-and-webhooks)
- [Testing, Test Cards, and Test Environment](#testing-test-cards-and-test-environment)
- [Refund Process](#refund-process)
- [Integration and Security](#integration-and-security)
- [Security and Compliance](#security-and-compliance)
- [Performance and Processing](#performance-and-processing)
- [Reporting](#reporting)
- [Apple Pay](#apple-pay)
- [Card Declines, Saved Cards, and Recurring Payments](#card-declines-saved-cards-and-recurring-payments)
- [Pre-Authorizations, Holds, and Multi-Currency](#pre-authorizations-holds-and-multi-currency)
- [Plugins](#plugins)
  - [WooCommerce](#woocommerce)
  - [Shopify](#shopify)
- [Getting Help](#getting-help)

***

## Merchant ID and API Credentials

### How do I get my Merchant ID and API credentials from the UPayments Dashboard?

1. Log in to the UPayments Dashboard.
2. Open **Payment Gateway Details** in the side menu ([Payment Gateway Details](https://my.upayments.com/api-service/plans)).
3. In the **Merchant API Detail** section, copy the credentials required for your integration, such as your Merchant ID, API Key, and Secret Key (HMAC). HMAC authentication is required for all authenticated API requests from the enforcement deadline, December 31, 2026 (Kuwait Time, KWT). See [Rollout and enforcement](https://developers.upayments.com/reference/hmac-authentication#rollout-and-enforcement).

Keep your API credentials confidential. Never expose the API Key or Secret Key (HMAC) in a browser or other client-side code. For mobile apps, see [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps). Store server-side secrets in environment variables or a secure secrets manager.


### What is the difference between the API Key and the Secret Key (HMAC)?

The **API Key** is used as the Bearer token in the `Authorization` request header. The **Secret Key (HMAC)** is used to generate and verify HMAC signatures.

These credentials serve different purposes and must not be used interchangeably.

### When is HMAC authentication enforced, and do I need to activate it?

The enforcement deadline is December 31, 2026 (Kuwait Time, KWT). Until then, the production environment accepts both HMAC-signed requests and Bearer-token-only requests. A request that includes HMAC headers with an invalid signature is rejected immediately with `401` `INVALID_SIGNATURE`, even before the deadline.

HMAC validation is enabled automatically for every merchant account, so there is nothing to activate. Copy your Secret Key (HMAC) from **Payment Gateway Details → Merchant API Detail** and sign each request. HMAC is fully supported and validated in the sandbox, so test your signing there first. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication#rollout-and-enforcement).

***

## Account Activation and API Keys

### My live (production) API key fields are empty in the Dashboard. What should I do?

Your production API key has not been issued yet. Contact [UPayments Customer Support](https://developers.upayments.com/page/contact-upayments) to complete activation. Once it is issued, it appears under **Payment Gateway Details → Merchant API Detail**.

### Does the Live/Test switch in the Dashboard turn my payment gateway on or off?

No. The switch only changes which credentials (production or sandbox) the Dashboard displays. It does not activate or deactivate your gateway.

### My API key was exposed. How do I get a new one?

Contact UPayments Support and ask for the key to be rotated. Each merchant account has one production API key, so agree on a time for the switch: once the key is replaced, the old one stops working. Copy the new key from **Payment Gateway Details → Merchant API Detail** and update every system that uses it.

### Can I have a second production API key for a staging or test website?

No. Each account has one production API key. Test new websites in the sandbox with the keys on the [Test Mode](https://developers.upayments.com/reference/test-environment-details) page. If several systems use the production key, you can set a different `notificationUrl` on each charge request.

### I'm a developer or agency building the integration. How do I get the merchant's API keys?

The merchant copies the keys from **Payment Gateway Details → Merchant API Detail** in their Dashboard and shares them with you securely. Until then, build and test with the public sandbox keys on the [Test Mode](https://developers.upayments.com/reference/test-environment-details) page.

### Does HMAC authentication cost extra? Do I need to do anything if a third-party platform integrates UPayments for me?

HMAC authentication is included at no extra cost. If your store runs on a platform that integrates UPayments on your behalf, the platform signs the requests; you don't need to change anything. If you aren't sure, ask your platform provider. For the official UPayments plugins, see [Do merchants using the official WooCommerce or Shopify plugins need custom development to implement HMAC authentication?](#do-merchants-using-the-official-woocommerce-or-shopify-plugins-need-custom-development-to-implement-hmac-authentication)

***

## Whitelabel API

### How do I activate the Whitelabel API feature?

To activate the Whitelabel API feature, please contact your UPayments Account Manager.

### What are the benefits of the Whitelabel API?

The Whitelabel feature allows merchants to display payment methods directly on their own checkout page instead of redirecting customers to a UPayments-hosted payment page.

UPayments V2 supports KNET, Credit Card, Apple Pay, Samsung Pay, and Google Pay with the Whitelabel feature, subject to the merchant account configuration and payment-method eligibility.

For more details, refer to the [Whitelabel and Non-Whitelabel API documentation](https://developers.upayments.com/reference/addcharge).

### How do I show only KNET, or choose the payment method for each order?

Use the Whitelabel API and send the method in `paymentGateway.src` (for example `knet` or `cc`). Your UPayments Account Manager enables whitelabel on your account. With a non-whitelabel key, the hosted page shows every method enabled on your account.

To turn a payment method off for all payments, use the [Payment Methods Toggle](https://developers.upayments.com/reference/payment-methods) in the Dashboard.

### Can I enable different payment methods for different countries or regions?

No. The payment methods enabled on your account apply to all your payments. With the Whitelabel API you can decide in your own checkout which methods to offer each customer.

### Can a whitelabel KNET payment link be opened more than once?

No. KNET allows each payment link to be opened only once. This is a KNET rule that UPayments cannot change. If the same KNET link is opened again, by the same payer or a different one, the payment fails with the error `duplicate merchant track ID`. Create a new charge for every payment attempt. Because of this rule, every whitelabel KNET result is final (`isTerminalStatus` = `1`).

***

## Non-Whitelabel API

### How can we fetch `track_id` when using the Non-Whitelabel API?

In the Non-Whitelabel API, the `track_id` can be retrieved from the query parameters of the `returnUrl` or `cancelUrl`, or from the payment notification webhook.

The `track_id` is generated after the cardholder selects a payment gateway and a transaction attempt is created.

### Why am I getting a 401 Unauthorized response when calling the Charge API even though my Bearer token is correct?

The request may be missing required JSON headers. Ensure that your request includes both of the following headers:

```http
Accept: application/json
Content-Type: application/json
```

Also verify that the Bearer API Key belongs to the correct merchant account and environment, and that all required authentication headers (`Authorization`, `X-Timestamp` and `X-Signature`) are present.

***

## Return URLs and Cancel URLs

### When will the customer be redirected to the `returnUrl` or `cancelUrl`?

After the customer completes the payment journey, UPayments redirects the customer's browser to the URLs supplied in the charge request:

- `returnUrl`: Used for a successfully captured payment (`CAPTURED`).
- `cancelUrl`: Used for unsuccessful, failed, or canceled payment attempts (for example, `NOT CAPTURED`).

The redirect URL may include transaction information such as `payment_id`, `result`, `tran_id`, `track_id`, `order_id`, `payment_type`, and `transaction_date`.

**Important:** A browser redirect is not sufficient proof of payment. Merchants must use the webhook notification and/or the Get Payment Status API to verify the payment on the server side before fulfilling an order.

***

## Payment Page and Payment Links

### How do I open the hosted payment page in Arabic when I call the API directly?

Send `"language": "ar"` in the [Make Charge](https://developers.upayments.com/reference/addcharge) request. Use `"en"` for English. For the plugins, see [How can merchants force the hosted payment page to display in Arabic instead of English?](#how-can-merchants-force-the-hosted-payment-page-to-display-in-arabic-instead-of-english)

### Can UPayments send the payment link to my customer by email or SMS?

Yes. Set `notificationType` in the [Make Charge](https://developers.upayments.com/reference/addcharge) request:

- `email`: sends the link by email (requires `customer.email`).
- `sms`: sends the link by SMS (requires `customer.mobile`).
- `all`: sends the link by email and SMS.
- `link`: returns the link in the response only.

`notificationType` is required when `paymentGateway.src` is `create-invoice`, and optional otherwise.

### Can I change the colours of the payment or invoice page, or the order of the payment methods?

No. The look of the UPayments-hosted payment and invoice pages and the order of the payment methods can't be customized. To design your own checkout and choose which methods to show, use the [Whitelabel API](https://developers.upayments.com/reference/whitelabel).

### Is there a UPayments SDK for Flutter, React Native, Capacitor or Cordova?

No. Apps built with these frameworks call the UPayments API from the merchant's own server, never from the app. Native [iOS and Android SDKs](https://developers.upayments.com/reference/sdks) are available. Never put the Secret Key (HMAC) or API Key in a mobile app.

***

## Multi-Merchant API

### How can sub-merchants receive deposits from transactions made on their platform?

With the Multi-Merchant feature, sub-merchants can receive their allocated transaction amounts directly into their respective registered bank accounts.

The sub-merchant's IBAN must be registered with UPayments under the sub-merchant account. The main merchant should ensure that the allocation details in `extraMerchantData` correctly represent the order split.

### Does the Multi-Merchant API support KFAST and Save Card?

Yes. Merchants using UPayments can use the KFAST and Save Card features when the relevant functionality is enabled and the required parameters are configured in the API.

- **KFAST** is designed for KNET and allows cardholders to tokenize and save their KNET debit card details for eligible future transactions.
- **Save Card** allows customers to tokenize and save eligible credit card details. Refer to the [create customer unique token documentation](https://developers.upayments.com/reference/createcustomeruniquetoken) and [Tokenization documentation](https://developers.upayments.com/reference/addcard) for more details.

### How do I split a customer payment between multiple merchants while including a commission and delivery fee?

Multi-merchant payments can be handled through a single parent payment using the `extraMerchantData` array. This array defines each sub-merchant's allocated amount and the main merchant's commission or charges.

A typical calculation is:

1. Calculate the total price of all products sold by the sub-merchants.

2. Calculate the main merchant's target earnings:

   `adminTarget = (productsTotalPrice * commissionRate) + deliveryFee`

3. Calculate the total amount paid by the customer:

   `grossTotal = productsTotalPrice + deliveryFee`

4. Calculate the percentage to use for `ccCharge` and `knetCharge`:

   `percentageAmount = (adminTarget / grossTotal) * 100`

**Example**

- Two sub-merchants each sell products worth 500 KWD.
- Delivery fee: 200 KWD.
- Main merchant commission: 10% of the product total.

```text
productsTotalPrice = 500 + 500 = 1,000 KWD
adminTarget = (1,000 * 0.10) + 200 = 300 KWD
grossTotal = 1,000 + 200 = 1,200 KWD
percentageAmount = (300 / 1,200) * 100 = 25%
```

A simplified request example is:

```json
{
  "order": {
    "id": "ORDER-12345",
    "reference": "REF-12345",
    "description": "Marketplace order",
    "currency": "KWD",
    "amount": 1200
  },
  "extraMerchantData": [
    {
      "amount": 600,
      "ccCharge": 25,
      "ccChargeType": "percentage",
      "knetCharge": 25,
      "knetChargeType": "percentage",
      "ibanNumber": "SUBMERCHANT-IBAN-1"
    },
    {
      "amount": 600,
      "ccCharge": 25,
      "ccChargeType": "percentage",
      "knetCharge": 25,
      "knetChargeType": "percentage",
      "ibanNumber": "SUBMERCHANT-IBAN-2"
    }
  ]
}
```

In this example, each sub-merchant receives 450 KWD after the 10% product commission is deducted. The main merchant receives 100 KWD commission plus the 200 KWD delivery fee, for a total of 300 KWD.

**Important:**

- The sum of all `extraMerchantData.amount` values must equal `order.amount`.
- Each sub-merchant IBAN must be registered with UPayments under the relevant sub-merchant account.
- The same approach supports multiple sub-merchants, variable product values, delivery fees, and commission rates.

Refer to the [Multi-merchant API documentation](https://developers.upayments.com/reference/multi-merchant-api) for the full request model and integration details.

### What distinguishes the KFAST feature from the Save Card feature?

- **KFAST:** Specifically designed for KNET. It allows cardholders to securely save their KNET debit card details through tokenization for faster eligible future payments.
- **Save Card:** Allows customers to save eligible credit card details through tokenization.

### How do I configure payment methods for my sub-merchants?

Payment methods are configured at the main merchant account level and apply to all sub-merchants. Payment methods cannot be configured individually for each sub-merchant.

### Why does a split payment return `422 IBAN is invalid`?

The `ibanNumber` must belong to a sub-merchant that has its own UPayments account, registered under your main account and verified. Verification usually takes 1 to 3 business days. `ibanNumber` can be at most 30 characters.

### What does an error saying a sub-merchant has exceeded its daily payment limit mean?

The sub-merchant has reached its daily payment limit. Contact UPayments Customer Support to review the limit.

### Can split payments be used with invoices, Auto Deduct, saved cards or authorization?

| Feature | Works with a split payment |
| :------ | :------------------------- |
| Saved cards | Yes |
| Split at capture (Authorization) | Yes, send `extraMerchantData` with the capture |
| Invoices (`create-invoice`) | No |
| Auto Deduct | No |

### Can I hide the KNET fee on the payment page?

No. The KNET fee shown on the UPayments-hosted payment page can't be hidden.

### How are funds settled for marketplace or multi-merchant platforms using the Multi-Merchant API?

When a marketplace uses `extraMerchantData` to allocate a customer payment:

- Each sub-merchant's allocated sales amount is settled directly to the sub-merchant's registered bank IBAN, after applicable charges or commissions.
- The platform's commission or other allocated amount is routed separately to the main merchant.
- The platform does not need to collect all customer funds into its primary bank account and then distribute the sub-merchant shares manually.

The main merchant must ensure that the sub-merchants are registered and that the allocation amounts and IBAN details are valid.

### Can marketplace platforms refund their commission share on multi-merchant orders?

Yes. The Multi-Merchant Refund flow supports refunds that include sub-merchant amounts, the main merchant's commission, or both.

The flow consists of two steps:

**Step 1: Initiate the single refund**

When the main merchant wants to include its own commission in the refund, pass:

```json
{
  "refundFromMainMerchant": true
}
```

When this option is used, the single-refund response includes a `mainMerchantRefundPayload` for the main merchant's portion.

**Step 2: Create the multi-merchant refund**

Call:

```http
POST /api/v1/create-multivendor-refund
```

Use the refund payload returned by Step 1. The supported refund can cover:

- The sub-merchant portion only.
- The main merchant's commission portion.
- A combined refund covering the sub-merchant and main merchant portions.

For this supported Multi-Merchant Refund flow, the standard 100-fils refund fee is waived.

For request and response details, refer to the [Multi-Merchant Refund API documentation](https://developers.upayments.com/reference/multi-merchant-refund).

***

## Checking Payment Status and Webhooks

### What is the payment response, and how can I receive it?

In three ways: the `returnUrl` / `cancelUrl` redirect (for the customer's screen), the signed [webhook](https://developers.upayments.com/reference/webhook) to your `notificationUrl`, and [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus). Only the webhook (after signature validation) and Get Payment Status confirm a payment. See [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle).

### Is there an endpoint to check whether a payment has been successfully captured?

Yes: [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) (`GET /get-payment-status/{track_id}`). Use it with a webhook, not instead of one. Both work the same way in the sandbox and in production.

### How can we get the payment ID, transaction ID, order ID, payment status, and transaction time?

From the webhook, from the `returnUrl` / `cancelUrl` query string (where included), or from Get Payment Status. Field list: [Webhook](https://developers.upayments.com/reference/webhook).

### What is the recommended approach for implementing a payment inquiry?

Create the charge with `returnUrl`, `cancelUrl` and `notificationUrl`; redirect the customer to the payment link; update your order from the verified webhook; and call Get Payment Status when a webhook is missing or unclear, or to reconcile. Step by step: [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle).

### How can I detect and handle successful, failed, or canceled payments?

Use the redirect for the customer's screen, the webhook to update your backend, and Get Payment Status to verify. Mark an order final only when `isTerminalStatus` is true. Every result and what to do: [Payment State Reference](https://developers.upayments.com/reference/payment-states).

### How should our system confirm whether an order is genuinely paid or expired?

Reconcile on the server, never from the redirect: receive the webhook, call `GET /get-payment-status/{track_id}` when needed (the endpoint also supports the documented `session_id` and `invoice_id` lookups), and treat a status as final only when `isTerminalStatus` is true.

Payment links expire after **30 minutes** by default (`paymentLinkExpiryInMinutes`, non-whitelabel). Whitelabel KNET links always expire after 7 minutes. On expiry, UPayments sends a webhook with `result` `NOT CAPTURED` and `isTerminalStatus` true.

### Why does our endpoint receive multiple webhook notifications for the same transaction?

An intermediate status (such as `AUTHENTICATION_INITIATED`) can be sent before the final one, and the same event can arrive twice. Store each event under `track_id` + `result` + `isTerminalStatus`, fulfill each order once, return HTTP 200 for duplicates, and never let an older or non-terminal notification overwrite a terminal result. Details: [Webhook](https://developers.upayments.com/reference/webhook).

### How should we verify the final payment status if a webhook is delayed or missed?

Call Get Payment Status. Webhooks are not retried, so run a reconciliation job for orders still waiting, with exponential backoff (800 requests per minute for all APIs). Don't mark an order paid from an intermediate status or a redirect.

### How do I match a webhook to my own order, or pass my own data with a payment?

- The `order.id` you sent in the charge comes back as `requested_order_id` in the webhook and in Get Payment Status. Use it to find your order.
- Any custom data you send in `customerExtraData` comes back as `trn_udf`. Avoid `&` in this value, because the webhook body is not URL-encoded.

See the field list on [Webhook](https://developers.upayments.com/reference/webhook).

### Is there a list of UPayments IP addresses to allow for webhooks?

No. Webhooks are sent from `upayments.com` subdomains, and no IP list is published. Verify the webhook signature instead of the source address. See [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures).

### Can UPayments check whether a webhook was sent to my server?

Yes. Send the `track_id` and the payment time to [UPayments technical support](https://developers.upayments.com/page/contact-upayments). Support can check when the webhook was sent, what it contained, and how your server responded.

***

## Testing, Test Cards, and Test Environment

### Are there test credit card credentials available for testing UPayments payment processing features?

Yes. Refer to the [Test Cards documentation](https://developers.upayments.com/reference/test-cards) for the available test card details and testing instructions.

### Can I test Apple Pay, Google Pay or Samsung Pay in the sandbox?

No. There are no test cards for wallets. Test KNET and cards in the sandbox, and test wallets with real cards in production. See [Can Apple Pay transactions be completed in the Sandbox environment?](#can-apple-pay-transactions-be-completed-in-the-sandbox-environment)

***

## Refund Process

### Can we have more than one partial refund for the same transaction?

Yes. More than one partial refund can be created for a single transaction until the remaining refundable amount has been fully refunded.

### How long after a transaction can we issue a refund? Can we refund a transaction after one year?

The published refund limits differ by payment method:

- **KNET:** Refunds can be initiated up to 6 months after the original payment.
- **Credit Cards:** There is no time restriction on card refunds.

Merchants should confirm eligibility through the refund API and contact UPayments Support if a transaction is outside the expected period.

### Can we refund more than the original transaction amount?

No. A refund cannot exceed the original transaction amount. UPayments validates the refundable amount to prevent over-refunding.

### What happens if a refund is initiated after settlement when there is no longer sufficient balance in the merchant account?

The merchant must top up the UPayments account balance before the refund can be processed successfully.

### Will I receive a webhook notification after a refund is created?

Yes. Pass a `notifyUrl` in the refund request (single, multi-merchant or bulk refund) and UPayments sends refund webhooks to that URL. Refund webhooks have the same format, fields and signature as [payment webhooks](https://developers.upayments.com/reference/webhook); verify the signature with the `notifyUrl` you sent. Use the [Refund Status API](https://developers.upayments.com/reference/checkrefundstatus) as the source of truth for the refund result.

The Multi-Merchant Refund flow has its own request options and notification behavior. Refer to the [Multi-Merchant Refund API documentation](https://developers.upayments.com/reference/multi-merchant-refund) for the supported `notifyUrl` configuration.

### How do I check the final status of a refund?

Use the Refund Check Status API. The initial refund response does not necessarily represent the final outcome of the refund processing. Merchants should query the status endpoint periodically, using a controlled schedule such as a background job, until the final status is available.

Refer to the [Refund Status documentation](https://developers.upayments.com/reference/checkrefundstatus).

### Which ID should I use to trigger a refund?

In the [Create Refund](https://developers.upayments.com/reference/refund) request, pass the UPayments `order_id` from [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) or the payment webhook in the `orderId` field. `refund_order_id` has the same value, so you can use either. Don't pass your own `order.id` (returned as `requested_order_id`). The same field is used for every payment method, including KNET, Credit Cards and Apple Pay. See the Create Refund page for the full request.

### Are partial refunds supported?

Yes. Partial refunds are supported across the payment methods available in the UPayments ecosystem, subject to the refundable balance and the applicable payment-method rules.

### Why does Create Refund return `422` for `requireApproval`?

`requireApproval` must be the number `0` or `1`, not `true` or `false`. With `0`, the refund is processed without approval in the Dashboard. With `1`, you must also send `refundReason`. `orderId` and `totalPrice` are always required. See [Create Refund](https://developers.upayments.com/reference/refund).

### Can I cancel a refund?

Yes, but only while its status is Initiated, before it is refunded or deposited. Call [Delete Refund](https://developers.upayments.com/reference/delete-refund) (`POST`) with the `orderId` and the `refundOrderId` from the Create Refund response. The refund then shows `REFUND CANCELLED`. A refund that is already Refunded can't be canceled. A refund sent with `requireApproval: 1` can't be canceled through the API while it waits for approval, because it is created only after someone approves it in the UPayments Dashboard. For multi-merchant refunds, use [Delete Multi-Merchant Refund](https://developers.upayments.com/reference/delete-multi-merchant-refund).

### Does UPayments notify customers when a refund is issued?

Automated customer notifications by SMS or email for refunds must be handled by the merchant unless a specific enabled refund or notification flow provides otherwise.

***

## Integration and Security

### Does the API support Idempotency Keys?

The API does not currently support standard Idempotency-Key request headers for all payment operations. Merchants should implement their own duplicate-request protection, especially when retrying requests after network timeouts.

For webhook processing, merchants must also make their notification handler idempotent so repeated notifications do not create duplicate business operations.

### Can I reuse my Magento module credentials for direct API calls?

Yes. The API credentials used for a Magento integration can also be used for direct server-to-server API calls, provided that the credentials belong to the correct merchant account and environment. Requests must include the Bearer token and the HMAC headers (`X-Timestamp` and `X-Signature`), which are required for all authenticated API requests from December 31, 2026 (Kuwait Time, KWT).

### How are webhooks secured?

UPayments includes HMAC signature information in server-to-server webhook notifications. Merchants should validate the incoming signature before trusting the notification or updating an order's payment status.

The webhook request includes the `X-Timestamp` and `X-Signature` headers. Refer to [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures) for the verification procedure and code examples.

### Do merchants using the official WooCommerce or Shopify plugins need custom development to implement HMAC authentication?

No custom coding is required when using the supported official UPayments plugins and applications.

- **Use the latest version** of the official UPayments plugin or app. Only the latest versions support HMAC; older versions may stop working at any time, which would stop your transactions.
- **WooCommerce:** Enter the API Key from **Payment Gateway Details → Merchant API Detail** in the plugin settings. The Secret Key (HMAC) field is optional: if you leave it empty, UPayments handles HMAC signing for you.
- **Shopify, Magento, OpenCart, CS-Cart and Odoo:** Enter your API Key only. UPayments handles HMAC signing for you.

### What causes a 401 Unauthorized (`INVALID_SIGNATURE`) or Missing Signature Headers error?

All of these return `401` `INVALID_SIGNATURE`:

1. `X-Timestamp` or `X-Signature` is missing (from the enforcement deadline; before it, production accepts Bearer-token-only requests).
2. The timestamp is not Unix time in seconds (10 digits), or it is more than 1 minute old.
3. The signature was made with the API Key instead of the Secret Key (HMAC).
4. The signed path or body doesn't match the request: sign `timestamp + METHOD + path after /api/v1/ + exact raw body` (empty body for `GET`). The path includes path parameters and the query string, e.g. `get-payment-status?session_id={session_id}`.

Fixes and examples: [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) and [Troubleshooting](https://developers.upayments.com/reference/troubleshooting).

***

## Security and Compliance

### What is UPayments' PCI-DSS compliance status, and how does it affect our PCI scope?

UPayments maintains PCI-DSS Level 1 certification and operates within the applicable Central Bank of Kuwait regulatory framework. Card entry and tokenization are designed to take place on UPayments-hosted payment pages and acquiring payment gateways, rather than on the merchant's own servers.

When a merchant's integration uses the hosted payment experience and cardholder data does not pass through or reside on the merchant's systems, the integration may qualify for a reduced PCI scope such as SAQ A. The merchant remains responsible for confirming the correct assessment scope with its Qualified Security Assessor (QSA) or compliance assessor based on its actual website, application, and payment flows.

### What are the security responsibilities of UPayments versus the merchant?

Security is a shared responsibility.

**UPayments responsibilities**

- Maintains PCI-DSS Level 1 payment infrastructure and card-data protection controls.
- Supports the applicable regulatory and payment-security requirements.
- Handles 3D Secure (3DS) bank verification where applicable.
- Signs server-to-server webhook notifications so merchants can verify their origin and integrity.

**Merchant responsibilities**

- **API authentication:** Protect API Keys and Secret Keys (HMAC), and generate the required HMAC signature for authenticated API requests.
- **Token management:** Use unique, non-predictable customer identifiers and tokens for saved-card and subscription flows.
- **Transaction verification:** Verify payment status using server-to-server webhooks or the Get Payment Status API instead of relying only on browser redirects.
- **Webhook validation:** Verify incoming webhook signatures before processing the notification.
- **Redirect validation:** Validate redirect data on the server, use unique order and tracking identifiers, and prevent duplicate processing.
- **Secret protection:** Never embed API secrets in web or mobile frontend code, public repositories, or client-accessible configuration.

### How does HMAC verification work for incoming webhooks versus outgoing API requests?

Both use HMAC-SHA256 with the Secret Key (HMAC), Base64-encoded, with a 1-minute window. Only the signed string differs:

| Direction | String to sign |
| :-------- | :------------- |
| Your request to UPayments | `X-Timestamp` + HTTP method + path after `/api/v1/` (with path parameters and query string) + raw JSON body |
| Webhook from UPayments | `X-Timestamp` + `POST` + full `notificationUrl` + raw body (`key=value` pairs, not JSON, not URL-encoded) |

Verify the webhook on the raw body before any parsing. Details: [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) and [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures).

***

## Performance and Processing

### Is the refund response synchronous or asynchronous?

Refund requests are queued for batch processing. Batches are processed every 4 hours. The immediate API response confirms that the request was received; merchants should use the Refund Status API to check the final result.

### How long does it take for a customer to receive refunded funds?

Refund processing times are:

- **KNET:** Within 4 hours.
- **Visa/Mastercard:** Up to 14 days.

Actual crediting times may vary depending on the payment method, issuing bank, and processing rules.

### What are the API rate limits?

All UPayments APIs share the same rate limit: **800 requests per minute**. If you exceed it, your API client is temporarily blocked, so implement retry logic with exponential backoff and avoid unnecessary polling.

### How long can a request take before it times out?

Requests time out after **25 seconds**. If a Make Charge request times out, you don't receive a payment link, so the customer can't pay that charge. Create a new charge and send the customer to the new link.

**Auto Deduct is different:** it charges the saved card without a link, so a repeated request can charge the customer twice. Don't send it again automatically. If you have the `trackId`, check [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus). If you don't, contact UPayments technical support with your `order.id` and the time of the request first.

### How many decimal places can amounts have?

KWD amounts accept up to **3 decimal places**, e.g. `2.500`. The minimum charge amount is **0.001 KWD**, and `order.amount` can't be more than 1,000,000. For other currencies, the minimum applies to the amount after conversion to KWD.

### What happens if I send the same request twice?

- **Charge:** each request creates a new charge, so a repeated request charges the customer again.
- **Refund:** you can refund the same payment more than once only with partial refunds. The total of all refunds can't be more than the original payment amount.

***

## Reporting

### Can I get payout or deposit reports through an API?

You can use the [Sales Report API](https://developers.upayments.com/reference/sales-report) to retrieve transaction sales data. Detailed deposit and payout reports are currently available exclusively through the UPayments Merchant Dashboard.

***

## Apple Pay

### Why does Apple Pay redirect customers to a web page instead of opening the native iOS payment sheet?

This is expected when using a web-based checkout integration. Standard web checkout integrations generate a UPayments-hosted payment page and redirect the customer to it; they do not automatically open Apple's native biometric payment sheet.

To use Apple's native payment sheet through PassKit, merchants must:

1. Integrate the UPayments Native iOS SDK (`uInterfaceSDK`).
2. Request UPayments Technical Support to enable the native Apple Pay flag on the merchant account.
3. Complete the Apple Pay Payment Processing Certificate setup using a CSR generated by UPayments.
4. Complete the native integration and coordinate the required testing with UPayments.

Refer to the [Native iOS SDK documentation](https://developers.upayments.com/reference/native-ios-sdk) for integration details, and for the go-live steps, see the [Native Apple Pay Integration Go-Live Guide](https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide).

### What is the difference between `apple-pay` and `apple-pay-knet`?

UPayments supports two distinct Apple Pay payment routes:

- `apple-pay`**:** Routes payments through international card acquiring networks, such as Visa and Mastercard. Foreign-currency payments may be supported where multi-currency is enabled and the transaction is eligible.
- `apple-pay-knet`**:** Routes payments exclusively through Kuwait's local KNET debit network and accepts KWD only.

Merchants should select the appropriate payment method based on their required acquiring route and currency.

### Can Apple Pay transactions be completed in the Sandbox environment?

No. Apple Pay does not support dummy test card numbers in the UPayments Sandbox environment.

Testing requires an eligible Apple device with a provisioned payment card and an environment enabled for Apple Pay. Merchants must coordinate testing with UPayments using an eligible production or staging setup. A test that uses a live payment card may create a real transaction, so agree on the test procedure with UPayments before proceeding.

***

## Card Declines, Saved Cards, and Recurring Payments

### Why are many of my customers' payments failing?

Most failed payments are declined by the customer's bank or card network, not by UPayments. Common reasons are "Do Not Honour", insufficient funds, an incorrect PIN, a risk rule on the card, or a customer who left the payment page until it expired. Check the `result` and gateway response in Get Payment Status and look them up in [Decline Codes](https://developers.upayments.com/reference/decline-codes).

If many customers are affected at once, contact [UPayments technical support](https://developers.upayments.com/page/contact-upayments) with the `track_id`s and times of the failed payments, and say whether all customers or only some are affected.

### Why are cards issued in Europe or North America declined?

UPayments blocks payments by cards whose issuing bank is in Europe or North America, and by cardholders in some countries. The full list is in [Payment Restrictions](https://developers.upayments.com/reference/decline-codes#payment-restrictions). Contact UPayments Customer Support if your business needs to accept these cards.

### Why do live card payments or subscription charges fail with HTTP 400 and the response `{"status": false, "message": "BLOCKED"}`?

This response indicates that the transaction has been blocked by UPayments gateway controls. Possible causes include:

- Gateway risk or fraud-prevention rules.
- Cardholder transaction-velocity restrictions.
- An unauthorized or unapproved card-tokenization attempt.
- Missing account-level permissions for recurring or server-to-server payment operations.

For server-to-server recurring billing through `/auto-deduct`, the merchant account must be approved for the required recurring-payment and tokenization privileges. Contact UPayments Support to investigate the transaction and verify the account's enabled features.

### Why does passing `tokens.customerUniqueToken` to `/api/v1/charge` return an error saying "not enabled as an aggregator"?

Card tokenization and saved-card capabilities require compliance verification and account-level feature activation.

Before using these features, merchants must:

1. Complete the required PCI-DSS compliance verification and provide the applicable documentation, such as SAQ A or AOC where requested.
2. Request activation of the saved-card and tokenization functionality for their merchant account.
3. Obtain the required permissions for server-to-server Merchant-Initiated Transactions (MIT) when recurring billing is required.

Once enabled, merchants can save eligible customer cards and initiate permitted server-to-server recurring charges using customer tokens.

### Auto Deduct returns an error that it isn't enabled. Which cards can I charge with Auto Deduct?

Auto Deduct must be enabled on your merchant account by your UPayments Account Manager. To enable it, contact them and share your completed SAQ A for PCI compliance. See [Enable Auto Deduction](https://developers.upayments.com/reference/create-auto-deduct-request#enable-auto-deduction).

Once enabled, [Auto Deduct](https://developers.upayments.com/reference/autodeduct) charges **saved credit cards only**; KNET and KFAST cards can't be charged, and Auto Deduct payments can't be split between sub-merchants.

### What format should `customerUniqueToken` have?

Use an integer of 8 to 18 digits that is unique for each of your customers and not predictable. KFAST needs exactly 8 digits. Don't use the customer's phone number on its own. See [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).

***

## Pre-Authorizations, Holds, and Multi-Currency

### Does UPayments support temporary authorization holds and partial capture, for example for catch-weight grocery items or rentals?

Yes. Hold the amount with `POST /authorize`, then capture it (fully or partly) with `POST /authorize/{order_id}/capture`, or release it with `POST /authorize/{order_id}/void`.

* **Cards and wallets:** the amount is held, not charged. After a partial capture the rest is released.
* **KNET:** the customer is charged the full amount at authorization; any amount you don't capture is refunded.
* **Maximum hold:** 24 hours for KNET, 7 days for cards.

Rules and examples: [Authorization](https://developers.upayments.com/reference/authorization).

### Which payment methods support foreign currencies such as USD, SAR, AED, and EUR?

UPayments supports foreign-currency transactions for eligible payment methods, subject to account activation and payment-method rules.

**Payment methods that may support foreign currencies:**

- Credit Cards (Visa/Mastercard).
- Standard Apple Pay (`apple-pay`).
- Google Pay.

All payments are converted to KWD when the customer pays and are deposited to the merchant in KWD on the next business day (T+1).

**KWD-only payment methods:**

- KNET.
- Apple Pay KNET (`apple-pay-knet`).

KNET and Apple Pay KNET charge the customer in KWD only. You can still create the payment in another currency: the amount is converted to KWD when the customer pays. For example, a whitelabel KNET charge for 20 USD opens the KNET page showing the KWD equivalent (about 6.100 KWD). The merchant is paid in KWD on the next business day (T+1).

Merchants requiring multi-currency processing must ensure the feature is enabled on their account and that the requested currency is supported. Refer to the [Multi-Currency API documentation](https://developers.upayments.com/reference/multi-currency) for details.

***

## Plugins

### WooCommerce

#### How do I resolve the issue where UPayments does not appear or function with the new WooCommerce Checkout Block?

The latest UPayments WooCommerce plugin supports the WooCommerce Checkout Block (WooCommerce 8.3+) for standard product orders. See [Core Block Checkout Support](https://developers.upayments.com/reference/woocommerce-core-block-checkout-support). First update to the latest plugin version.

Use the classic checkout shortcode instead if you sell subscriptions (Auto Deduction), if your checkout is heavily customized, or if UPayments still does not appear in the Checkout Block:

1. Open the WordPress Admin Dashboard.
2. Navigate to **Pages → Checkout → Edit**.
3. Open the editor options and switch to the **Code editor**.
4. Back up the existing checkout page content.
5. Replace the checkout content with the following shortcode:

```text
[woocommerce_checkout]
```

6. Save the page and refresh the checkout page to confirm that the UPayments payment method is displayed.

If the issue persists, contact UPayments Support with the plugin version and relevant configuration details. Do not share administrator passwords in an unsecured support request.

#### What is the latest WooCommerce plugin version, and where can I download it?

Download the latest UPayments WooCommerce plugin from the [official WooCommerce Plugin GitHub repository](https://github.com/upaymentskwt/woocommerce/tree/main).

Enable plugin auto-updates where possible so that the store receives supported fixes and updates.

#### Do WooCommerce merchants need custom development to implement HMAC authentication?

No. Merchants using the official UPayments WooCommerce plugin do not need to implement HMAC signing themselves. Update the plugin to the **latest version** and enter the API Key from **Payment Gateway Details → Merchant API Detail** in the plugin settings. The Secret Key (HMAC) field is optional: if you leave it empty, UPayments handles HMAC signing for you.

#### What causes the WooCommerce checkout error "Sorry, it seems that there are no available payment methods" or "Not a valid API request"?

This issue commonly occurs because of an environment or credential mismatch. Check the following:

- **Test Mode enabled with Live API credentials:** Use Sandbox credentials when Test Mode is enabled.
- **Test Mode disabled with Sandbox credentials:** Production mode must use the merchant's active Production API credentials.
- **Incorrect API credentials:** Verify that the configured API Key belongs to the correct merchant account and environment.
- **Merchant account not activated:** Confirm that the merchant account and live transaction-processing permissions have been activated.

Also verify that the plugin is up to date and configured with the correct credentials.

#### How can merchants force the hosted payment page to display in Arabic instead of English?

The latest supported versions of the UPayments WooCommerce plugin and Shopify application provide a Payment Page Language setting.

Merchants can open the plugin or application settings and set the payment-page language to:

```text
ar
```

This forces the UPayments hosted payment page to display in Arabic regardless of the shopper's browser language preference.

#### Can WooCommerce display KNET and Credit Card as separate payment options on the checkout page?

This depends on the integration mode:

- **Non-Whitelabel:** Customers are redirected to a unified UPayments-hosted payment page that displays the payment methods enabled for the merchant account. KNET and Credit Card are not displayed as separate payment radio buttons on the merchant's WooCommerce checkout page.
- **Whitelabel:** Merchants can integrate and display individual payment methods directly on their own checkout page, allowing KNET and Credit Card to appear as separate choices. This requires the Whitelabel integration and the corresponding payment-method selection implementation.

#### WooCommerce shows "UPayments: Something went wrong" or "An error occurred while initiating payment", for example after a PHP upgrade. What should I do?

Install the latest UPayments WooCommerce plugin from the [official GitHub repository](https://github.com/upaymentskwt/woocommerce/tree/main) and check the API Key in the plugin settings. Older plugin versions can fail after a PHP upgrade and don't support HMAC. If the error continues, contact UPayments technical support with your plugin, WooCommerce and PHP versions.

#### A payment is `CAPTURED` in UPayments, but the WooCommerce order shows cancelled or keeps changing status. Why?

This happens with old plugin versions. Update to the latest plugin. To confirm what UPayments sent, give UPayments technical support the `track_id`: support can check the webhook that was sent to your store and your store's response.

#### Why don't I see the customer's address in the UPayments Dashboard?

The plugin sends payment details only, not the full order. You can see the customer's address in **WooCommerce → Orders**.

### Shopify

#### Do Shopify merchants need custom development to implement HMAC authentication?

No custom HMAC development is required when using the official UPayments Shopify application. Update the application to the latest version and enter your API Key from **Payment Gateway Details → Merchant API Detail**. There is no Secret Key (HMAC) to enter: UPayments handles HMAC signing for the Shopify app.

#### How can Shopify merchants force the hosted payment page to display in Arabic?

In the latest supported version of the UPayments Shopify application, open the Payment Page Language setting and select `ar`. This forces the hosted payment page to display in Arabic regardless of the shopper's browser language preference.

#### Why do I get `400 Bad Request` when installing the UPayments Shopify app or clicking Manage?

The store's email address is already used by another Shopify store connected to UPayments. Each store needs a unique email. Change the store email to an alias, for example `name+storename@yourdomain.com`, then install the app again.

#### Why do Shopify payments fail with "There was an issue processing your payment"?

Check the following:

- The Shopify feature is enabled on your UPayments account. Contact your UPayments Account Manager or [support@upayments.com](mailto:support@upayments.com) to enable it.
- The production API Key is entered in the Shopify payment settings.
- Your account uses the non-whitelabel (hosted page) mode. The Shopify app supports non-whitelabel only.

***

## Getting Help

### How do I contact UPayments technical support, and what should I include?

Use the channels on [Contact UPayments](https://developers.upayments.com/page/contact-upayments): email API support, message us on WhatsApp, or book a technical meeting. To get a faster answer, include:

- Your Merchant ID, or your registered email or phone number.
- How you integrated: direct API, WooCommerce (with the plugin version), Shopify, or another platform.
- The environment: sandbox or production.
- The full endpoint URL, the request body and the full response.
- The `track_id`s (or invoice IDs) of the affected payments, with their date and time.
- For failed payments: whether all customers or only some are affected, and since when.
- For HMAC errors: the code that builds your signature.

Never send your API Key or Secret Key (HMAC) in an open channel or a screenshot.

<br />