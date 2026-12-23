---
title: Guide for AI Coding Agents
excerpt: Rules an AI coding agent (or developer) must follow when generating a UPayments integration.
deprecated: false
hidden: false
metadata:
  title: UPayments Integration Rules for AI Coding Agents
  description: Mandatory rules for generating UPayments integration code - server-side credentials, HMAC signing, payment confirmation, webhook validation and idempotency, retries, amounts and limits.
  robots: index
next:
  description: ''
---
Follow these rules when you generate or review code that integrates with the UPayments API. Each rule matches how the API works today and links to the page that documents it.

## Machine-readable sources

* Page index: [llms.txt](https://developers.upayments.com/llms.txt) and the [Documentation Index](https://developers.upayments.com/reference/documentation-index). Add `.md` to any page URL to get it as Markdown.
* API definition (OpenAPI 3.1): `upayments-api.json`, rendered in the [API reference](https://developers.upayments.com/reference/addcharge).
* MCP server: `https://developers.upayments.com/mcp`.
* Terms: [Terminology](https://developers.upayments.com/reference/terminology).
* Going live: [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist).
* Testing and errors: [Testing Your Integration](https://developers.upayments.com/reference/testing-your-integration) and [Troubleshooting](https://developers.upayments.com/reference/troubleshooting).
* Flow and states: [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle) and [Payment State Reference](https://developers.upayments.com/reference/payment-states).

## Credentials

1. **Call UPayments only from your server.** Send every API request from server-side code. Never put the API Key or the Secret Key (HMAC) in browser JavaScript, a mobile app bundle, or any other client-side code. Load them from environment variables or a secrets vault. For mobile apps, have your backend create the payment and return only `data.link`; see [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps) and [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication).
2. **Use the right key for the environment.** Sandbox keys work only with `https://sandboxapi.upayments.com/api/v1`; production keys only with `https://uapi.upayments.com/api/v1`. Never use production keys in tests.
3. **Use a whitelabel or a non-whitelabel key, not both.** One API Key supports one mode. Whitelabel requests must send `paymentGateway.src`: one of `knet`, `cc`, `samsung-pay`, `apple-pay`, `apple-pay-knet`, `google-pay` or `create-invoice`. Use `cc` for Amex cards.

## Signing every request

4. Send these headers on every request: `Authorization: Bearer {API Key}`, `X-Timestamp` (Unix time in UTC seconds), `X-Signature`, `Content-Type: application/json`, `Accept: application/json`. Always sign requests: production accepts Bearer-token-only requests only until December 31, 2026 (Kuwait Time, KWT), and a request with an invalid signature is rejected immediately with `401` `INVALID_SIGNATURE`.
5. Build `X-Signature` as `Base64(HMAC-SHA256(timestamp + HTTP_METHOD + path + rawBody, Secret Key (HMAC)))`:
   * `path` is everything after `/api/v1/` with no domain, including path parameters and the query string, e.g. `charge`, `get-payment-status/{track_id}` or `get-payment-status?session_id={session_id}`.
   * `rawBody` is the exact JSON string you send. Serialize the body once and use the same string for signing and sending. For `GET` requests use an empty string.
   * Generate a new timestamp and signature for each request. A signature is valid for 1 minute.

## Confirming a payment

6. **A redirect is not confirmation.** Never mark an order as paid because the customer reached `returnUrl`. The redirect can be skipped, repeated or edited by the customer.
7. **Confirm on the server.** Treat a payment as paid only when a signed webhook or [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) (`GET /get-payment-status/{track_id}`) shows `result` = `CAPTURED`.
8. **Act only on terminal results.** A result is final only when `isTerminalStatus` is `1` (webhook) or `true` (Get Payment Status). That happens only for captured, refunded and expired payments, and for every KNET result of a whitelabel KNET payment; `FAILED`, `CANCELED` and `ERROR` on other payments can still change. Do not treat `PENDING`, an empty result or an intermediate result such as `AUTHENTICATION_INITIATED` as a failure; KNET results can take up to 13 minutes to be finalized.
9. **Reconcile missing webhooks.** UPayments does not resend a webhook that fails. If you have no terminal result, call Get Payment Status with the `track_id`.
10. **Late captures.** If a `CAPTURED` result arrives for an order you already closed, refund it with [Create Refund](https://developers.upayments.com/reference/refund) instead of ignoring it.

## Handling webhooks

11. **Validate the timestamp and signature before anything else.** Reject a webhook whose `X-Timestamp` is more than 60 seconds from your server time (signatures are valid for 1 minute). Read the raw body before any body parser runs. Compute `Base64(HMAC-SHA256(X-Timestamp + "POST" + full notification URL + raw body, Secret Key (HMAC)))` and compare it with `X-Signature` using a constant-time comparison. Reject the request if they differ. The full URL starts with `https://` (unlike request signing, which uses the relative path). See [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures).
12. **Parse the body as `key=value` pairs joined with `&`, not JSON.** Values are not URL-encoded: split on `&` and the first `=`, and don't URL-decode (a form parser turns `+` into a space). `gateway_response` inside it is a JSON string.
13. **Make the handler idempotent.** The same payment can be notified more than once (intermediate then final, or the same event twice). Store each event once under the key `track_id` + `result` + `isTerminalStatus` (not `track_id` alone, which the intermediate and final results share), fulfill each order once with a conditional update, and never let an older or non-terminal notification overwrite a terminal result. See [Webhook](https://developers.upayments.com/reference/webhook).
14. **Respond with HTTP 200** once the notification is stored, including for a duplicate you already processed. UPayments times out after 25 seconds and does not resend, so store first and process in the background.

## Retries and duplicates

15. **The API has no idempotency key.** Every request is processed as new.
16. **Do not retry a charge automatically.** Each `POST /charge` creates a new payment, and reusing the same `order.id` is not rejected, so it does not prevent duplicates. If a request times out (25 seconds), do not resend it in a loop: no payment link was returned, so create a new charge when the customer tries again. Never resend a timed-out Auto Deduct request automatically: it charges the saved card without a link, so the customer could be charged twice.
17. **Never retry Auto Deduct blindly.** `POST /auto-deduct` charges the saved card immediately, and reusing the same `order.id` is not rejected, so a repeated request can charge the customer twice.
18. **Check before retrying a refund.** A payment can be refunded more than once (partial refunds), so a repeated refund request can refund twice. Check the refund with [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) before retrying. The total refunded can't be more than the original payment.
19. **Respect the rate limit.** All APIs share 800 requests per minute. Retry rate-limited requests with exponential backoff and do not poll in tight loops.

## Amounts and data

20. Send amounts as JSON numbers. The minimum is `0.001` KWD (other currencies: after conversion to KWD). KWD amounts accept up to 3 decimal places (e.g. `2.500`).
21. Send `customerUniqueToken` as an integer of 8–18 digits.
22. Follow the field lengths in the API reference; for example `order.id` max 50, `reference.id` max 35, `language` `en` or `ar`.
23. For a multi-merchant payment, the `extraMerchantData[].amount` values must add up to `order.amount`.
24. For whitelabel checkouts, call [Check Payment Button Availability](https://developers.upayments.com/reference/paymentbuttonavailabilitystatus) and show only the payment methods that are available.
