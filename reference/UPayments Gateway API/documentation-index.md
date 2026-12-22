---
title: Documentation Index
excerpt: Every UPayments API page in one place - endpoints, authentication, webhooks, SDKs, plugins, guides and troubleshooting.
deprecated: false
hidden: false
metadata:
  title: UPayments API Documentation Index
  description: Index of all UPayments API documentation - every endpoint with its method and path, authentication, webhooks, SDKs and plugins, integration guides and troubleshooting pages.
  robots: index
next:
  description: ''
---
Use this page to find the right page without browsing the whole site. AI agents can also read [llms.txt](https://developers.upayments.com/llms.txt) or add `.md` to any page URL, and should follow the [Guide for AI Coding Agents](https://developers.upayments.com/reference/ai-agent-guide).

## Start here

* [Getting Started Guide](https://developers.upayments.com/reference/getting-started-guide): zero to a working sandbox integration, then production, with one complete example.
* [Upgrade from V1 to V2](https://developers.upayments.com/reference/upgrade-from-v1-to-v2): move an integration from UInterface V1 (legacy) to V2 - endpoints, authentication, field mapping, plugins and go-live.
* [Welcome](https://developers.upayments.com/reference/overview): what UInterface is and which payment methods it supports.
* [Terminology](https://developers.upayments.com/reference/terminology): what each payment term, ID and credential means.
* [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle): the full flow from payment creation to refund and reconciliation, with diagrams, and which signal to trust for each decision.
* [Payment State Reference](https://developers.upayments.com/reference/payment-states): every payment, authorization, refund and deposit state, how it can change, and what to do.
* [Testing Guide](https://developers.upayments.com/reference/testing-guide): sandbox URL, test keys ([Test Mode](https://developers.upayments.com/reference/test-environment-details)) and [Test Cards](https://developers.upayments.com/reference/test-cards).
* [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist): production readiness checklist (credentials, secrets, HTTPS, authentication, webhooks, idempotency, retries, logging, monitoring, errors, reconciliation, data protection, alerts) and sandbox vs production differences.

## Authentication

Every request needs `Authorization: Bearer {API Key}`, `X-Timestamp` and `X-Signature`.

* [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication): how to sign requests with the Secret Key (HMAC), with code in several languages, plus the rollout and enforcement rules (enabled automatically; enforcement deadline December 31, 2026 (Kuwait Time, KWT)).
* [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures): how to verify webhooks from UPayments.

Sandbox base URL: `https://sandboxapi.upayments.com/api/v1`. Production base URL: `https://uapi.upayments.com/api/v1`. Rate limit: 800 requests per minute across all APIs. Timeout: 25 seconds.

## Endpoints

### Payments

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Make Charge](https://developers.upayments.com/reference/addcharge) | `POST /charge` | Creates a payment and returns a payment link in `data.link`. |

### Authorization

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Authorize](https://developers.upayments.com/reference/authorize) | `POST /authorize` | Holds (reserves) the amount on the customer's card without charging it. |
| [Capture](https://developers.upayments.com/reference/capture) | `POST /authorize/{order_id}/capture` | Charges an amount that was held with Authorize. |
| [Void](https://developers.upayments.com/reference/void) | `POST /authorize/{order_id}/void` | Releases the full held amount of an authorization without charging it. |

### Auto Deduct

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Create Auto Deduct Request](https://developers.upayments.com/reference/autodeduct) | `POST /auto-deduct` | Charges a saved card without sending the customer to a checkout page. |

### Tokens and Cards

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken) | `POST /create-customer-unique-token` | Registers a customer unique token (an integer of 8–18 digits) that you choose for one of your customers. |
| [Add Card](https://developers.upayments.com/reference/addcard) | `POST /add-card` | Returns a link in `data.link` to a secure page where the customer saves a new card against their customer unique token. |
| [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards) | `POST /retrieve-customer-cards` | Lists the cards saved for a customer unique token. |

### Refunds

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Create Refund](https://developers.upayments.com/reference/refund) | `POST /create-refund` | Creates a refund for a captured payment. |
| [Delete Refund](https://developers.upayments.com/reference/delete-refund) | `POST /delete-refund` | Cancels a single-merchant refund by its order ID. |
| [Delete Multi-merchant Refund](https://developers.upayments.com/reference/delete-multi-merchant-refund) | `POST /delete-multivendor-refund` | Cancels a multi-merchant refund while its status is still initiated. |
| [Bulk Refund by Reference](https://developers.upayments.com/reference/bulk-refund-by-reference-api) | `POST /bulk-refund-by-reference` | Refunds every CAPTURED single-merchant payment that has the given `reference`. |
| [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund) | `POST /create-multivendor-refund` | Step 2 of a multi-merchant refund. |

### Status

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) | `GET /get-payment-status/{track_id}` | Returns the current state of a payment by its `track_id` (sent in the webhook and in the `returnUrl` / `cancelUrl` query string). |
| [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) | `GET /check-refund/{order_id}` | Returns whether a single-merchant refund has been refunded (`data.is_refunded`) and when (`data.refunded_date`). |
| [Get Multi-merchant Refund Status](https://developers.upayments.com/reference/checkrefundstatus) | `GET /check-refund-status/{order_id}` | Returns the refund state of a multi-merchant payment, including the per-sub-merchant `refundPayload`, by the payment's `order_id`. |
| [Check Payment Button Availability](https://developers.upayments.com/reference/paymentbuttonavailabilitystatus) | `GET /check-payment-button-status` | Whitelabel only. |
| [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) | `GET /get-deposit-status/{track_id}` | Returns whether a captured payment has been deposited (settled) to your bank account (`data.transaction.deposited`) and when. |
| [Fetch Bulk Refund Details](https://developers.upayments.com/reference/fetch-bulk-refund-details) | `POST /fetch-bulk-refund-by-reference` | Lists the refunds created by Bulk Refund by Reference for a reference, with pagination. |

### Reports

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Sales Report](https://developers.upayments.com/reference/sales-report) | `GET /reports/sales` | Returns paginated sales records with customer, products, totals and deposit details, filtered by date range and keyword. |

### Currency

| Endpoint | Method and path | What it does |
| :------- | :-------------- | :----------- |
| [Currency Rate List](https://developers.upayments.com/reference/currency-rate-list) | `GET /get-currency-rate-list` | Returns the KWD exchange rate (`kwd_rate`) for each supported currency. |

## Webhooks

* [Webhook](https://developers.upayments.com/reference/webhook): when webhooks are sent, the body format (`key=value` pairs, not URL-encoded, not JSON), the fields, and `isTerminalStatus`.
* [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures): signature check.
* [Possible Gateway Responses](https://developers.upayments.com/reference/possible-gateway-responses): every `result` value and what it means.

## SDKs and plugins

* [SDKs](https://developers.upayments.com/reference/sdks): [iOS SDK](https://developers.upayments.com/reference/native-ios-sdk) ([Native iOS Integration](https://developers.upayments.com/reference/native-ios-integration), [Native Apple Pay Go-Live Guide](https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide), [Native Integration for Web App](https://developers.upayments.com/reference/native-web-integration)) and [Native Android SDK](https://developers.upayments.com/reference/native-android-sdk).
* Plugins: [WooCommerce](https://developers.upayments.com/reference/woocommerce) ([Core Block Checkout Support](https://developers.upayments.com/reference/woocommerce-core-block-checkout-support), [Auto Deduction (Subscriptions)](https://developers.upayments.com/reference/woocommerce-auto-deduction-subscriptions)), [Shopify](https://developers.upayments.com/reference/shopify), [Magento](https://developers.upayments.com/reference/magento), [OpenCart](https://developers.upayments.com/reference/opencart), [CS-Cart](https://developers.upayments.com/reference/cs-cart), [Odoo](https://developers.upayments.com/reference/odoo). Overview: [Ready-Made Plugins](https://developers.upayments.com/reference/readymade-plugins).

## Integration guides

* Section overviews: [Initiate Payment](https://developers.upayments.com/reference/make-charge), [Check Status](https://developers.upayments.com/reference/check-status), [Tokens](https://developers.upayments.com/reference/tokens), [Reports](https://developers.upayments.com/reference/reports), [Getting Started](https://developers.upayments.com/reference/getting-started-with-your-api).
* Ready-made integration: [Plug-and-Play Integration](https://developers.upayments.com/reference/plugandplay-integration). Security: [PCI-DSS Level 1 Compliance](https://developers.upayments.com/reference/pcidss-level-1-compliance).
* Hosted or own checkout: [Whitelabel & Non-Whitelabel](https://developers.upayments.com/reference/whitelabel-api), [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel), [Whitelabel](https://developers.upayments.com/reference/whitelabel).
* Saved cards: [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken), [Add Card](https://developers.upayments.com/reference/addcard), [With Retrieving Saved Cards](https://developers.upayments.com/reference/retrieve-saved-cards), [KFAST Save Card (KNET Integration)](https://developers.upayments.com/reference/kfast-save-card).
* Hold then charge: [Authorization](https://developers.upayments.com/reference/authorization).
* Recurring charges: [Auto Deduction](https://developers.upayments.com/reference/create-auto-deduct-request).
* Split payments: [Multi-merchant](https://developers.upayments.com/reference/multi-merchant-overview), [Multi-merchant Payment](https://developers.upayments.com/reference/multi-merchant-api).
* Invoices: [Create Invoice](https://developers.upayments.com/reference/create-invoice).
* Currencies: [Multi-Currency](https://developers.upayments.com/reference/multi-currency), [Currency Rate List](https://developers.upayments.com/reference/currency-rate-list).
* Payment methods: [Payment Methods Toggle](https://developers.upayments.com/reference/payment-methods).
* Refunds: [Refund](https://developers.upayments.com/reference/refunds).

## Troubleshooting

* [Troubleshooting](https://developers.upayments.com/reference/troubleshooting): problem, possible cause, diagnosis and solution for every area of the integration.
* [Testing Your Integration](https://developers.upayments.com/reference/testing-your-integration): sandbox test scenarios, test cards, webhook, timeout, duplicate and authentication tests.
* [Decline codes and Error handling](https://developers.upayments.com/reference/decline-codes): card decline codes and what to tell the customer.
* [Possible Gateway Responses](https://developers.upayments.com/reference/possible-gateway-responses): payment results and gateway response codes.
* [Frequently Asked Questions (FAQ)](https://developers.upayments.com/reference/faqs): authentication errors (401, `INVALID_SIGNATURE`), duplicate webhooks, refunds, rate limits and plugin errors.
* Every error body has a `message` field; see the error responses on each endpoint in the API reference.
