---
title: Testing Your Integration
excerpt: How to test a UPayments integration in the sandbox - credentials, test cards, success, failure, pending, cancel and expiry scenarios, webhooks, timeouts, duplicates and authentication failures.
deprecated: false
hidden: false
metadata:
  title: Testing a UPayments Integration
  description: Sandbox testing guide for the UPayments API - official test credentials and test cards, payment scenarios (successful, failed, pending, canceled, expired), webhook testing, timeouts, duplicate notifications and authentication failures.
  robots: index
next:
  description: ''
---
Use this guide to test every path of your integration in the sandbox before you go live. It only uses test credentials and test cards that UPayments publishes. Where the sandbox has no official way to trigger a situation, the guide says so and shows how to test **your own code** for it instead.

For errors you hit along the way, see [Troubleshooting](https://developers.upayments.com/reference/troubleshooting).

## Sandbox environment

| Item | Sandbox | Production |
| :--- | :------ | :--------- |
| Base URL | `https://sandboxapi.upayments.com/api/v1` | `https://uapi.upayments.com/api/v1` |
| Keys | Shared test keys (below) | Your keys from the UPayments Dashboard |
| Cards | Test cards only | Real cards only |
| Money | None moves | Real |

The sandbox follows the production rules, so test them too:

* every request needs `Authorization`, `X-Timestamp` and `X-Signature` (see [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication)), and a signature is valid for 1 minute;
* requests time out after 25 seconds, and the rate limit is 800 requests per minute;
* webhooks are signed the same way, are not retried, and are sent to any public `notificationUrl` you pass.

**Limits of the sandbox**

* Test cards work only for **KNET** and **credit cards**. Apple Pay, Samsung Pay and Google Pay can't be tested with test cards.
* The KNET test gateway is not available in every country.
* Test cards don't work in production, and production keys don't work with test cards.

## Test credentials

These are the shared sandbox credentials published on [Test Mode](https://developers.upayments.com/reference/test-environment-details). They are public, so never use them for anything real.

| Credential | Value |
| :--------- | :---- |
| API Key, non-whitelabel (hosted payment page) | `NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL` |
| API Key, whitelabel (your own checkout, send `paymentGateway.src`) | `Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T` |
| Secret Key (HMAC) | `sk_test_01a0a4b450b4c4738b586d7f33134d44` |

An API Key works in one mode only. Test with the key that matches the mode you will use in production.

## Test cards

From [Test Cards](https://developers.upayments.com/reference/test-cards).

**KNET**

| Card number | Expiry | PIN | Result |
| :---------- | :----- | :-- | :----- |
| `8888880000000001` | `09/30` | Any 4 digits | Captured |
| `8888880000000001` | Any other expiry | Any 4 digits | Not Captured |

**Credit cards (Mastercard)**

Only the cards published here can be used; there are no Visa test cards.

| Card number | 3-D Secure enrolled |
| :---------- | :------------------ |
| `5123450000000008` | Yes |
| `2223000000000007` | Yes |
| `5111111111111118` | No |
| `2223000000000023` | No |

The **expiry date** you enter decides the gateway response:

| Expiry | Gateway code |
| :----- | :----------- |
| `01/39` | `APPROVED` |
| `05/39` | `DECLINED` |
| `04/27` | `EXPIRED_CARD` |
| `08/28` | `TIMED_OUT` |
| `01/37` | `ACQUIRER_SYSTEM_ERROR` |
| `02/37` | `UNSPECIFIED_FAILURE` |
| `05/37` | `UNKNOWN` |

The test cards can produce every one of these gateway codes.

The **CVV** decides the security-code check:

| CVV | Response |
| :-- | :------- |
| `100` | `MATCH` |
| `101` | `NOT_PROCESSED` |
| `102` | `NO_MATCH` |

## Payment scenarios

For every scenario, check three things: the webhook your endpoint received, the answer from [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) (`result` and `isTerminalStatus`), and your own order status.

| Scenario | How to trigger it | What to check |
| :------- | :---------------- | :------------ |
| **Successful payment, KNET** | Pay with KNET card `8888880000000001`, expiry `09/30`, any 4-digit PIN. | `result` `CAPTURED`, `isTerminalStatus` true; customer sent to `returnUrl`; order **paid** once. |
| **Successful payment, card** | Pay with `5123450000000008`, expiry `01/39`, CVV `100` (complete the 3-D Secure step). Repeat with `5111111111111118` (no 3-D Secure). | Gateway code `APPROVED`; `result` `CAPTURED`, terminal; order **paid** once. |
| **Failed payment, KNET** | KNET card `8888880000000001` with any expiry other than `09/30`. | `result` `NOT CAPTURED`; customer sent to `cancelUrl`; order not paid. On a whitelabel KNET payment the result is terminal. |
| **Failed payment, card** | Card `5123450000000008` with expiry `05/39` (`DECLINED`), `04/27` (`EXPIRED_CARD`), `01/37`, `02/37` or `05/37`; or CVV `102` (`NO_MATCH`). | Not `CAPTURED`; customer sent to `cancelUrl`. On a non-whitelabel payment `isTerminalStatus` stays false (the customer can still pay), so your order must stay **awaiting payment**, not *failed*. |
| **Pending payment** | There is no official test card that forces `PENDING`. Expiry `08/28` returns the gateway code `TIMED_OUT`. `PENDING` is **never sent in a webhook**: you see it only when you call Get Payment Status while the payment is in progress. | Your code treats any non-terminal result (`PENDING`, `AUTHENTICATION_INITIATED`, empty) from Get Payment Status as **not final**: no fulfillment, no failure, and it checks again later. |
| **Canceled payment** | On the KNET page, click **Cancel**. | `result` `CANCELED`; customer sent to `cancelUrl`; order not paid. Terminal on a whitelabel KNET payment; otherwise wait for a terminal result. |
| **Expired payment link** | Create a non-whitelabel charge with `"paymentLinkExpiryInMinutes": 1` and don't pay. (Whitelabel KNET links always expire after 7 minutes.) | Webhook with `result` `NOT CAPTURED` and `isTerminalStatus` `1`; order **payment failed**. |
| **Amount and currency** | Charge an amount with 3 decimals, e.g. `20.125` KWD. | `total_price` and `currency_type` in Get Payment Status match your order. The minimum amount is 0.001 KWD. |

Each scenario's results are described in [Payment State Reference](https://developers.upayments.com/reference/payment-states).

## Webhook testing

**Setup**

* Your `notificationUrl` must be a public HTTPS URL. While developing locally, use an HTTPS tunnel to your machine.
* Sign-check webhooks with the sandbox Secret Key (HMAC) and the exact `notificationUrl` you sent.
* Before using real webhooks, check your signature code with the test vector on [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures#test-vector).

**Tests**

| Test | How | Expected |
| :--- | :-- | :------- |
| Valid webhook | Pay with a successful test card. | Your endpoint returns `200`, stores the event, and the order becomes **paid**. |
| Body format | Log the raw body of a real sandbox webhook. | Your parser reads it as `key=value` pairs without URL-decoding; `gateway_response` stays a JSON string. |
| Changed body | Resend a stored webhook to your endpoint with one character of the body changed, keeping its headers. | `401`; nothing stored. |
| Wrong secret | Point your endpoint at a different secret for one test. | Every webhook returns `401`. |
| Old timestamp | Resend a stored webhook more than 60 seconds after its `X-Timestamp`. | `401`. |
| Endpoint down | Stop your endpoint, pay, then start it again. | No webhook arrives (no retries). Your reconciliation job finds the result with Get Payment Status. |
| Slow endpoint | Make your endpoint wait longer than 25 seconds before replying, then pay. | UPayments times out and doesn't resend. Your reconciliation job still finds the result. |

## Timeout scenarios

UPayments requests time out after **25 seconds**. The sandbox has no official way to make an API request time out, so test your own handling by simulating it on your side:

| Test | How (on your side) | Expected |
| :--- | :----------------- | :------- |
| Charge request times out | Point your client at a local address that accepts the connection but never answers, or set your client timeout very low for one test. | Your code shows the customer an error, **doesn't resend the charge automatically**, and lets the customer start again. |
| Status request times out | Same, for Get Payment Status. | The order stays **awaiting payment**; your code checks again later with backoff. |
| Gateway timeout during payment | Pay with card expiry `08/28` (`TIMED_OUT`). | Your code waits for a terminal result before changing the order. |
| Webhook response too slow | See *Slow endpoint* above. | Reconciliation picks up the result. |

## Duplicate notifications

The same payment can be notified more than once: an intermediate result before the final one, or the same event twice.

| Test | How | Expected |
| :--- | :-- | :------- |
| Same event twice | Within 60 seconds of receiving a webhook, send the same request (same body and headers) to your endpoint again. | `200` both times; the event is stored once; the order is fulfilled once. |
| Intermediate then final | Pay with a 3-D Secure card (`5123450000000008`) and log every webhook you receive (there may be more than one). | Each distinct event is stored; only the terminal one changes the order. |
| Non-terminal after terminal | After an order is **paid**, send your worker an older non-terminal event (from your log). | The order stays **paid**. |
| Webhook and return page at the same time | Pay and land on `returnUrl` while the webhook is processed. | The order is updated once, whichever arrives first. |

## Authentication failures

Run these against the sandbox on purpose and check that your code logs the error and doesn't retry in a loop.

| Test | How | Expected response |
| :--- | :-- | :---------------- |
| Wrong API Key | Send any request with a changed API Key. | `403` (`Not a valid API request`) |
| Missing API Key | Leave out the `Authorization` header. | `401` (`Unauthorized`) |
| Wrong Secret Key (HMAC) | Sign with a different secret. | `401` (`INVALID_SIGNATURE`) |
| Missing signature headers | Leave out `X-Timestamp` or `X-Signature`. | `401` (`INVALID_SIGNATURE`) |
| Expired signature | Sign with a timestamp more than 1 minute old. | `401` (`INVALID_SIGNATURE`) |
| Timestamp in milliseconds | Send a 13-digit timestamp. | `401` |
| Body changed after signing | Sign one JSON string and send a reformatted one (for example with different spacing). | `401` (`INVALID_SIGNATURE`) |
| Wrong path in the signature | Sign `/api/v1/charge` or the full URL instead of `charge`. | `401` (`INVALID_SIGNATURE`) |
| Missing JSON headers | Leave out `Accept: application/json` or `Content-Type: application/json`. | `401` |

## Before you go live

- [ ] Successful, failed, canceled and expired payments all end in the right order status.
- [ ] A failure that isn't terminal leaves the order **awaiting payment**.
- [ ] Each order is fulfilled once, even with duplicate webhooks.
- [ ] Changed, wrongly signed and old webhooks are rejected with `401`.
- [ ] Your reconciliation job finds results when webhooks are missing.
- [ ] Charges are never resent automatically after an error or timeout.
- [ ] Authentication failures are logged and not retried in a loop.

Then follow the [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist).
