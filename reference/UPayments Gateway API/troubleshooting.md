---
title: Troubleshooting
excerpt: Problems you may hit with the UPayments API - possible cause, how to diagnose it and how to fix it - for authentication, payments, redirects, webhooks, refunds, authorization, testing and plugins.
deprecated: false
hidden: false
metadata:
  title: UPayments API Troubleshooting
  description: Troubleshooting reference for the UPayments API - problem, possible cause, diagnosis and solution for 401 and signature errors, 403, 422, 429, timeouts, payment status, webhooks, refunds, authorization, sandbox testing and plugins.
  robots: index
next:
  description: ''
---
Find your problem in the tables below. Each row gives the likely cause, how to confirm it, and the fix. Card declines (insufficient funds, expired card and so on) are explained in [Decline codes](https://developers.upayments.com/reference/decline-codes); payment results in [Possible Gateway Responses](https://developers.upayments.com/reference/possible-gateway-responses).

If a problem isn't listed, contact [support@upayments.com](mailto:support@upayments.com) with the endpoint, the time, your `order.id`, the `track_id` if you have one, the HTTP status and the response body. Never send your Secret Key (HMAC).

## Authentication

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| `401 Unauthorized` on every request | Missing or wrong API Key, or a key from the other environment (sandbox vs production). The sandbox returns `403 Not a valid API request` for a wrong key. | Check the `Authorization` header is `Bearer {API Key}` and the base URL matches the key. | Use the sandbox key with `sandboxapi.upayments.com` and your production key with `uapi.upayments.com`. |
| `401` on Make Charge although the API Key is right | `Accept` or `Content-Type` header missing. | Log the request headers you send. | Send `Accept: application/json` and `Content-Type: application/json`. |
| `401` with `INVALID_SIGNATURE` | Signed with the API Key instead of the Secret Key (HMAC); wrong path; body changed after signing. | Log the exact string you sign (timestamp + method + path + body) next to the body you send. | Sign with the Secret Key (HMAC), the path after `/api/v1/` (e.g. `charge`), and the exact JSON string you send. Serialize the body once. |
| `401` `INVALID_SIGNATURE` with no signing mistake | `X-Timestamp` or `X-Signature` not sent; from the enforcement deadline (December 31, 2026 (Kuwait Time, KWT)) UPayments returns the same `INVALID_SIGNATURE` error for missing headers. | Log the request headers. | Send both headers on every request. |
| `401` `INVALID_SIGNATURE` only sometimes, or after a delay | Signature expired (the same error is returned): timestamp more than 1 minute old, in milliseconds, or as a date string; server clock wrong. | Compare `X-Timestamp` with the current Unix time in seconds (10 digits). | Create a new timestamp and signature for each request; sync the server clock (NTP). |
| `401` on `GET` requests only | A body (e.g. `{}`) was included in the signed string. | Check the signed string for `GET` requests. | For `GET`, sign with an empty body. |

## Creating payments

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| `403 Not a valid API request` | Request not allowed for this key or account (for example a feature that isn't enabled), or the environment doesn't match the key. The sandbox also returns this for a wrong API Key. | Check which key and base URL you use and which features are enabled on your account. | Use the right key for the environment; ask UPayments Support to enable the feature. |
| `422` with an `errors` object | A field is missing, too long or invalid. | Read the field names in `errors`. | Fix the fields as described in the [API reference](https://developers.upayments.com/reference/addcharge). Field limits: `order.id` 50, `reference.id` 35, `language` `en` or `ar`. |
| Charge rejected for its amount | Amount below 0.001 KWD (after conversion for other currencies), above 1,000,000, or with more than 3 decimals in KWD. | Check `order.amount`. | Send a number from 0.001 to 1,000,000, with up to 3 decimal places for KWD. |
| `422` / error when using `tokens.customerUniqueToken`: "not enabled as an aggregator" | Saved cards and tokenization are not enabled for your account. | Check whether saved cards are enabled on your account. | Complete the PCI-DSS verification (e.g. SAQ A or AOC) and ask UPayments to enable saved cards. |
| `400` with `{"status": false, "message": "BLOCKED"}` | Gateway risk rules, velocity limits, unapproved tokenization, or missing recurring-payment permissions. | Note the time, order ID and endpoint. | Contact UPayments Support with the details. For Auto Deduct, ask for recurring-payment and tokenization approval. |
| Whitelabel charge rejected | `paymentGateway.src` missing or invalid, or a non-whitelabel key used for whitelabel. | Check the key mode and `paymentGateway.src`. | Send one of `knet`, `cc`, `samsung-pay`, `apple-pay`, `apple-pay-knet`, `google-pay`, `create-invoice` with a whitelabel key. Amex uses `cc`. |
| Two payments created for one order | The charge request was sent again after an error or timeout. | Look for two charges with the same `order.id` (it isn't rejected). | Never resend a charge automatically; create a new one only when the customer tries again. |
| `429` responses | More than 800 requests per minute across all APIs. | Count your requests per minute, especially status polling. | Back off exponentially; rely on webhooks instead of tight polling. |
| No response after 25 seconds | Network issue or UPayments timeout. | Check your client timeout and logs. | Make Charge: no payment link was returned, so create a new charge. |

## Payment page and checkout

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| KNET link fails with `duplicate merchant track ID` | The same KNET payment link was opened twice. | Check whether the customer refreshed or reused the link. | Create a new charge for every attempt. |
| Payment method missing on the hosted page | The method isn't enabled for your account, or you use whitelabel and send a single method. | Check your key mode and the methods enabled in the Dashboard (Payment Methods Toggle). | Enable the method under **Account** → **Payment Methods** → **Payment Gateway**, or, for whitelabel, call [Check Payment Button Availability](https://developers.upayments.com/reference/paymentbuttonavailabilitystatus) and show only available methods. |
| Customer pays in another currency but is charged in KWD | KNET and Apple Pay KNET charge in KWD only; all payments are converted to KWD. | Check `currency_type` and `total_price` in Get Payment Status. | Expected behavior; see [Multi-Currency](https://developers.upayments.com/reference/multi-currency). |
| Payment link no longer works | The link expired (default 30 minutes; whitelabel KNET 7 minutes). | Check `paymentLinkExpiryInMinutes` and when the link was created. | Create a new charge. |

## Redirects and payment status

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| Order marked paid but money not received (or the reverse) | Order status set from the redirect instead of the server. | Compare your order with Get Payment Status. | Set the order status only from a verified webhook or Get Payment Status with a terminal result. |
| Customer lands on `cancelUrl` but later the payment is `CAPTURED` | The payment wasn't final when the customer was redirected; a non-whitelabel payment can still be completed. | Check `isTerminalStatus` in Get Payment Status. | Don't fail an order until the result is terminal. Refund late captures for closed orders with `requireApproval: 0`. |
| Payment stuck on `PENDING`, empty or `Processing` (seen in Get Payment Status; `PENDING` is never sent in a webhook) | Payment still being confirmed (KNET can take up to 13 minutes) or 3-D Secure not finished. | Call Get Payment Status and check `isTerminalStatus`. | Wait and check again with backoff; don't treat it as failed. |
| `FAILED` or `CANCELED`, but the customer pays later | Non-whitelabel results are final only when captured, refunded or expired. | Check `isTerminalStatus`. | Keep the order *awaiting payment* until the result is terminal. |
| `404 Transaction not found` on Get Payment Status | Wrong ID, for example your own `order.id` instead of `track_id`. | Check you pass `track_id` from the redirect, webhook or status response. | Use `track_id`. On non-whitelabel, a `track_id` exists only after the customer selects a payment method on the payment page. |
| Paid amount doesn't match the order | Different amount or currency than expected. | Compare `total_price` and `currency_type` with your order. | Don't fulfill automatically; review the order. |

## Webhooks

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| No webhook received | `notificationUrl` not public or not HTTPS, endpoint down or slower than 25 seconds, firewall blocking. Webhooks aren't retried. | Check your access logs for `POST` requests from `upayments.com` subdomains. | Make the URL public over HTTPS, reply within 25 seconds, and reconcile with Get Payment Status. |
| Webhook signature never matches | URL rebuilt from the request behind a proxy; body parsed before verification; wrong secret; string to sign uses the relative path. | Log the string you sign and compare it with `X-Timestamp` + `POST` + full URL + raw body. | Use the exact `notificationUrl` you sent, the raw body, and the Secret Key (HMAC). Test with the [test vector](https://developers.upayments.com/reference/validating-incoming-webhook-signatures#test-vector). |
| Genuine webhooks rejected as expired | Your server clock is off, or webhooks are queued before verification. | Compare `X-Timestamp` with your server time when the request arrives. | Sync your clock (NTP) and verify on arrival; the window is 1 minute. |
| Values look wrong after parsing (`+` became a space) | Body parsed with a URL-decoding form parser; values are not URL-encoded. | Compare the raw body with your parsed values. | Split on `&` and the first `=` without decoding. |
| Order fulfilled twice | Duplicate webhooks, or webhook and return page both fulfill. | Look for two events with the same `track_id`. | Store events under `track_id` + `result` + `isTerminalStatus` and fulfill with a conditional update. |
| Final result lost after an intermediate one | Events de-duplicated by `track_id` (or `track_id` + `order_id`) only. | Check whether a second event with a different `result` was skipped. | Use `track_id` + `result` + `isTerminalStatus` as the event key. |
| Paid order changed back to pending or failed | A late or non-terminal webhook overwrote a terminal result. | Check the order's status history. | Never move an order out of a terminal state. |

## Refunds

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| Refund rejected for balance | UPayments balance too low (for example after settlement). | Check your balance in the Dashboard. | Top up, then check the refund status before retrying. |
| Refund request returns `201` but `status: false` | A business error, such as insufficient balance or an already refunded payment. | Read `message` and `data.error_code`. | Fix the cause; a `201` alone doesn't mean success. |
| Refund can't be canceled | It is already **Refunded** or deposited, or it was sent with `requireApproval: 1` and still waits for approval. | Check Get Single Refund Status (`is_refunded`) and the pending approvals in the Dashboard. | Only Initiated refunds can be canceled. A refund waiting for approval isn't created until it is approved. |
| Refunded twice | Refund request repeated after a timeout. | List refunds for the payment. | Check the refund status before retrying; partial refunds are allowed, so a repeat is a second refund. |
| KNET refund not possible | Payment older than 6 months. | Check the payment date. | KNET payments can be refunded for 6 months. |
| Customer hasn't received the refund | Processing time. | Check `refunded_date`. | KNET: within 4 hours; cards: up to 14 days. |

## Authorization (hold and capture)

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| Capture returns `403 Total authorized amount already captured` | The authorization was already fully captured. | Check the transaction in Get Payment Status. | Don't capture again. |
| Void returns `403` "partially captured" | A partial capture was already made; void is full only. | Check whether you captured part of it. | The rest was already released; nothing to void. |
| Authorization disappeared | It expired (24 hours KNET, 7 days cards by default) and was voided. | Check `AuthorizationExpiryInMinutes` and the result (`VOIDED`). | Capture or void before expiry; create a new payment if needed. |
| Authorize returns a validation error about support | Authorization is not enabled for your account. | Read the error message. | Ask your UPayments Account Manager to enable it. |

## Sandbox and testing

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| Test card declined in production | Test cards work only in the sandbox. | Check the base URL and key. | Use real cards in production. |
| Apple Pay, Google Pay or Samsung Pay can't be tested | No test cards exist for wallets. | — | Test KNET and cards in the sandbox; test wallets with real cards in production. |
| KNET test page unavailable | The KNET test gateway isn't available in every country. | Check whether the KNET test page loads from your location. | Test with credit-card test cards meanwhile. |
| Sandbox works, production doesn't | Production keys, KYC, whitelabel activation or features not in place. | Go through the [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist). | Use production keys and URL; complete KYC; ask UPayments to activate features for the production key. |

## Plugins

| Problem | Possible cause | Diagnosis | Solution |
| :------ | :------------- | :-------- | :------- |
| WooCommerce: "Sorry, it seems that there are no available payment methods" or "Not a valid API request" | Test Mode with live keys (or the reverse), wrong keys, account not activated, or an old plugin. | Check Test Mode and the keys in the plugin settings. | Match the mode and keys; update the plugin. |
| UPayments missing in the WooCommerce Checkout Block | Old plugin version, subscriptions, or a heavily customized checkout. | Check the plugin and WooCommerce (8.3+) versions. | Update the plugin, or use the classic `[woocommerce_checkout]` shortcode. |
| Plugin asks for HMAC set-up | Old plugin version. | Check the plugin version. | Update the plugin: WooCommerce needs the API Key and Secret Key (HMAC); Shopify needs only the API Key. |
