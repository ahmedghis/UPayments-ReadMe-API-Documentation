---
title: Go-live Checklist
excerpt: 'Production readiness checklist - credentials, secrets, HTTPS, authentication, webhooks, idempotency, retries, logging, monitoring, errors, reconciliation, data protection and alerts - and how production differs from the sandbox.'
deprecated: false
hidden: false
metadata:
  title: UPayments Production Readiness Checklist
  description: Checklist for taking a UPayments integration live - production credentials, secret management, HTTPS, authentication, webhook verification, idempotency, retry policies, logging, monitoring, error handling, reconciliation, sensitive data protection and operational alerts, with sandbox vs production differences.
  robots: index
next:
  description: ''
---
Work through this checklist before you accept real payments. Each item matches how the UPayments API behaves today. If you haven't tested every scenario yet, start with [Testing Your Integration](https://developers.upayments.com/reference/testing-your-integration).

## Sandbox vs. production

| | Sandbox | Production |
| :- | :------ | :--------- |
| Base URL | `https://sandboxapi.upayments.com/api/v1` | `https://uapi.upayments.com/api/v1` |
| API Key and Secret Key (HMAC) | Shared, public test keys from [Test Mode](https://developers.upayments.com/reference/test-environment-details) | Your own keys from the UPayments Dashboard → **Payment Gateway Details** → **Merchant API Detail**. Sandbox and production keys are different. |
| Account | No account needed | A UPayments account verified under the <Anchor target="_blank" href="https://help.upayments.com/en/support/solutions/150000066323">Know your Customer</Anchor> (KYC) process |
| Features (whitelabel, multi-merchant, saved cards, multi-currency, authorization) | Test keys as published | Enabled on **your** account; whitelabel is activated for your **production** API Key by your Account Manager |
| Cards | [Test cards](https://developers.upayments.com/reference/test-cards) only (KNET and credit cards) | Real cards only; test cards don't work |
| Apple Pay, Google Pay, Samsung Pay | Can't be tested with test cards | Real wallets; native Apple Pay needs the [Native Apple Pay Go-Live Guide](https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide) |
| Money | None moves | Real payments, refunds and deposits (KWD, next business day for converted currencies) |
| Webhooks | Sent to any public `notificationUrl` | Sent to your production `notificationUrl` |
| Transactions in the Dashboard | — | Under **Invoices** (see [below](#invoices-for-your-live-transactions)) |
| Same in both | | HMAC signing (1-minute window), 25-second timeout, 800 requests per minute, webhooks signed and not retried, minimum amount over 0.050 KWD |

## 1. Production credentials

- [ ] Your UPayments account is verified (KYC) and the UInterface API is enabled. If you can't see your keys, contact [support@upayments.com](mailto:support@upayments.com) or [+965 1809888](https://wa.me/9651809888).
- [ ] Your production server uses the production API Key and Secret Key (HMAC) from <Anchor target="_blank" href="https://my.upayments.com/api-service/plans">Payment Gateway Details</Anchor> → **Merchant API Detail**.
- [ ] The base URL is `https://uapi.upayments.com/api/v1` (for example `https://sandboxapi.upayments.com/api/v1/charge` becomes `https://uapi.upayments.com/api/v1/charge`).
- [ ] The key mode matches your checkout: a whitelabel key for your own checkout (with `paymentGateway.src`), a non-whitelabel key for the hosted payment page.
- [ ] Every feature you use is enabled on your live account (whitelabel, multi-merchant, saved cards and tokenization, Auto Deduct, authorization, multi-currency).
- [ ] No sandbox key, URL or test card is left in production configuration, and no production key is used in test environments.

## 2. Secret management

- [ ] The API Key and Secret Key (HMAC) are stored in environment variables or a secrets vault, not in code, repositories or client-accessible configuration.
- [ ] Neither key is in a browser, a mobile app bundle or any other client-side code. Mobile apps get payment links from your backend; see [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps).
- [ ] Only the services that call UPayments can read the keys.
- [ ] You know what to do if a key is exposed: contact UPayments Support to have your keys reissued, then update your configuration.

## 3. HTTPS

- [ ] All calls to UPayments use HTTPS.
- [ ] `notificationUrl`, `returnUrl` and `cancelUrl` are public HTTPS URLs on your production domain.
- [ ] The `notificationUrl` is reachable from the internet (firewall, load balancer and WAF allow `POST` requests from `upayments.com` subdomains).
- [ ] The `notificationUrl` you send is exactly the URL your signature check uses (scheme, host, port, path and any query string).

## 4. Authentication

- [ ] Every request sends `Authorization: Bearer {API Key}`, `X-Timestamp`, `X-Signature`, `Content-Type: application/json` and `Accept: application/json`.
- [ ] The signature is `Base64(HMAC-SHA256(timestamp + METHOD + path + body))` with the Secret Key (HMAC): the path after `/api/v1/` (including path parameters and the query string), the exact JSON body you send, an empty body for `GET`. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication).
- [ ] A new timestamp (Unix seconds) and signature are made for every request.
- [ ] Your server clock is synchronized (NTP): signatures expire after 1 minute.
- [ ] Signing is tested in the sandbox and live before the HMAC enforcement deadline (December 31, 2026 (Kuwait Time, KWT)); after it, Bearer-token-only requests are rejected.
- [ ] All UPayments calls are made from your server only.

## 5. Webhook verification

- [ ] Your handler reads the raw body before any parser.
- [ ] It rejects (`401`) webhooks whose `X-Timestamp` is more than 60 seconds old.
- [ ] It verifies `X-Signature` = `Base64(HMAC-SHA256(X-Timestamp + "POST" + full notificationUrl + raw body))` with a constant-time comparison.
- [ ] It parses the body as `key=value` pairs without URL-decoding.
- [ ] It returns `200` within 25 seconds and processes the event in the background.
- [ ] It has been tested with the [test vector](https://developers.upayments.com/reference/validating-incoming-webhook-signatures#test-vector) and with real sandbox webhooks. See [Webhook](https://developers.upayments.com/reference/webhook).

## 6. Idempotency

The API has no idempotency key, and the same webhook can arrive more than once.

- [ ] Webhook events are stored once under `track_id` + `result` + `isTerminalStatus`.
- [ ] An order is marked *paid* with a conditional update ("only if not already final"), so it is fulfilled once.
- [ ] A terminal order is never moved back by a later or non-terminal notification.
- [ ] Side effects (shipping, emails, invoices) are tied to the order's change of state, not to receiving a webhook.
- [ ] Each payment attempt has its own `order.id`, and your system records which charge belongs to which order. A repeated `order.id` is not rejected by UPayments.

## 7. Retry policies

- [ ] **Charges, Auto Deduct, captures and refunds are never retried automatically.** Each request is processed as new, so a retry can charge or refund twice. After an error or timeout, check the status first.
- [ ] Read-only calls (Get Payment Status, Get Single Refund Status, Get Deposit Status) are retried with exponential backoff.
- [ ] `429` responses (over 800 requests per minute) are retried with exponential backoff, and status polling is kept low.
- [ ] Your HTTP client timeout matches UPayments' 25-second timeout.
- [ ] Your reconciliation job covers missed webhooks, because UPayments does not retry them.

## 8. Logging

- [ ] For every UPayments call, log: endpoint, HTTP status, `message`, your `order.id`, `track_id` (when known), and the time.
- [ ] For every webhook, log: arrival time, signature check result, `track_id`, `result`, `isTerminalStatus`, and whether it was new or a duplicate. Keep the raw body in your event store.
- [ ] **Never log** the API Key, the Secret Key (HMAC), the `Authorization` header or the string you sign.
- [ ] Logs with customer data (name, email, mobile) are access-controlled and kept only as long as you need them.

## 9. Monitoring

Track these on a dashboard:

- [ ] Payments created vs. payments `CAPTURED`.
- [ ] Orders still *awaiting payment* after their payment link expired (30 minutes by default).
- [ ] Webhooks received vs. payments created, and webhook signature failures.
- [ ] UPayments API errors by status (`401`, `403`, `422`, `429`, `5xx`) and timeouts.
- [ ] Webhook endpoint response time (must stay well under 25 seconds).
- [ ] Refunds created vs. refunds completed (`is_refunded`).
- [ ] Captured payments not yet deposited (`deposited` false).

## 10. Error handling

- [ ] Every 4xx is handled using the `message` (and `errors` for `422`); see [Troubleshooting](https://developers.upayments.com/reference/troubleshooting).
- [ ] A `201` response with `status: false` (for example a bulk refund with insufficient balance) is treated as an error.
- [ ] Card declines are handled as payment results, not API errors; customers can try another card. See [Decline codes](https://developers.upayments.com/reference/decline-codes).
- [ ] The customer sees a clear message when a payment can't be started, and can try again.
- [ ] Orders are failed only when the result is terminal (`isTerminalStatus` true); a non-terminal `FAILED` or `CANCELED` leaves the order *awaiting payment*.
- [ ] A `CAPTURED` payment for an order you already closed is refunded with `requireApproval: 0`.

## 11. Payment reconciliation

- [ ] A scheduled job calls [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) for orders without a terminal result after their link expired, and marks them from the result.
- [ ] Each paid order's `total_price` and `currency_type` are checked against your order.
- [ ] Settlement is checked with [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) and your bank statement (deposits are in KWD).
- [ ] Sales are compared with the [Sales Report](https://developers.upayments.com/reference/sales-report) and the **Invoices** in the UPayments Dashboard.
- [ ] Refunds are checked with [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) or [Get Multi-merchant Refund Status](https://developers.upayments.com/reference/checkrefundstatus) until refunded.
- [ ] Your UPayments balance covers expected refunds (top up if needed).

## 12. Sensitive data protection

- [ ] Card details are entered only on UPayments or acquirer pages (hosted page, KNET page, wallets), never on your servers. This keeps your PCI scope smaller (for example SAQ A); confirm your scope with your assessor.
- [ ] If you use saved cards, you completed the PCI-DSS verification UPayments asked for (such as SAQ A or AOC).
- [ ] Customer unique tokens are unique and not guessable: don't use a bare phone number; combine your internal user ID with it (8–18 digits).
- [ ] Personal data you send (`customer.name`, `email`, `mobile`, `customerExtraData`) is only what you need, and is protected in your systems.
- [ ] Support requests never include your Secret Key (HMAC) or admin passwords.

## 13. Operational alerts

Alert your team when:

- [ ] Any `401` (`INVALID_SIGNATURE` or `Unauthorized`) appears in production: keys, clock or signing changed.
- [ ] Webhook signature or timestamp failures rise: wrong secret, wrong `notificationUrl`, or clock drift.
- [ ] No webhooks arrive for a period while payments are being created.
- [ ] Orders stay *awaiting payment* well after their link expired.
- [ ] `429` or timeouts rise.
- [ ] A paid amount doesn't match the order.
- [ ] Refunds fail for balance, or stay unrefunded longer than expected (KNET 4 hours, cards 14 days).
- [ ] A captured payment isn't deposited by the next business day.
- [ ] Unusual `BLOCKED` responses or decline rates appear.

## First live transaction

1. Make a small real payment (more than 0.050 KWD) with a real card.
2. Check the webhook, Get Payment Status and your order status.
3. Find the transaction under **Invoices** in the UPayments Dashboard.
4. Refund it and check the refund status.

## Invoices for your live transactions

Live transactions can be verified by referring to the Invoices on the <Anchor target="_blank" href="https://my.upayments.com/invoice/normal-invoices">UPayments Dashboard</Anchor>.


<Image alt="UPayments Dashboard Invoices list" src="https://files.readme.io/b2e8be2-image.png" align="center" width="75% " />


Invoices can be found on your UPayments Portal -> **Invoices** section for successful and failed transactions.

Payment details, including payment time, payment status, payment method, unique order ID, and unique track ID, can be found inside the invoices


<Image alt="Payment successful page shown after a live transaction" src="https://files.readme.io/4a02ef5-image.png" align="center" width="75% " border={true} />

