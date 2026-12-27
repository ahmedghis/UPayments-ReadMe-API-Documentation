---
title: Getting Started Guide
excerpt: Go from zero to a working sandbox integration, then to production - credentials, signing, first request, payment, redirect, webhook, status check, errors, testing and go-live, with one complete example.
deprecated: false
hidden: false
metadata:
  title: UPayments Getting Started Guide
  description: Step-by-step guide to integrate the UPayments API - sandbox credentials, environment setup, HMAC authentication, first request, Make Charge, redirects, webhooks, Get Payment Status, error handling, testing and moving to production, with a complete Node.js example.
  robots: index
next:
  description: ''
---
This guide takes you from nothing to a working sandbox integration, and then to production. Every step uses the same example: a small shop server that sells one 20 KWD order. The [complete code](#complete-example) is at the end of the page.

You'll need: a server that can make HTTPS requests and can be reached from the internet (for webhooks), and about an hour.

```mermaid
sequenceDiagram
    autonumber
    actor C as Customer
    participant S as Your server
    participant U as UPayments sandbox
    S->>U: GET /get-currency-rate-list (step 5)
    C->>S: POST /checkout
    S->>U: POST /charge (step 6)
    U-->>S: data.link
    S-->>C: Redirect to data.link (step 7)
    C->>U: Pays with a test card
    U->>S: Webhook to notificationUrl (step 8)
    U-->>C: Redirect to returnUrl / cancelUrl
    C->>S: GET /payment/return?track_id=...
    S->>U: GET /get-payment-status/{track_id} (step 9)
    U-->>S: result, isTerminalStatus
    S-->>C: "Thank you, your payment was received."
```

## 1. Account setup

* **Sandbox:** you don't need an account to start. UPayments publishes shared sandbox keys (step 2), and no real money moves.
* **Production:** you need a UPayments merchant account with the UInterface API enabled and a **verified** account (KYC). To get one, contact [support@upayments.com](mailto:support@upayments.com) or +965 1809888. Features such as whitelabel, multi-merchant, saved cards or multi-currency are enabled on your account by UPayments.

## 2. Obtain API credentials

You need two values. They do different jobs:

| Credential | Used for | Sent in a request? |
| :--------- | :------- | :----------------- |
| **API Key** | Identifies your account: `Authorization: Bearer {API Key}` | Yes |
| **Secret Key (HMAC)** | Signs your requests (`X-Signature`) and verifies UPayments webhooks | **Never** |

**Sandbox keys** (from [Test Mode](https://developers.upayments.com/reference/test-environment-details)):

| Key | Value |
| :-- | :---- |
| API Key, non-whitelabel (used in this guide) | `NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL` |
| API Key, whitelabel | `Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T` |
| Secret Key (HMAC) | `sk_test_01a0a4b450b4c4738b586d7f33134d44` |

One API Key works in one mode only: **non-whitelabel** (customers pay on the UPayments hosted page, which shows every enabled method) or **whitelabel** (your own checkout; you must send `paymentGateway.src`). This guide uses non-whitelabel.

**Production keys:** in the UPayments Dashboard, open **Payment Gateway Details** → **Merchant API Detail**. Sandbox and production keys are different.

## 3. Environment configuration

| Setting | Sandbox | Production |
| :------ | :------ | :--------- |
| Base URL | `https://sandboxapi.upayments.com/api/v1` | `https://uapi.upayments.com/api/v1` |
| API Key | Sandbox key above | From the Dashboard |
| Secret Key (HMAC) | Sandbox secret above | From the Dashboard |
| Cards | [Test cards](https://developers.upayments.com/reference/test-cards) only | Real cards only |

Keep keys in environment variables or a secrets vault, never in code or in a browser or mobile app ([why](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps)). The example reads:

```bash .env (sandbox)
UPAYMENTS_BASE_URL=https://sandboxapi.upayments.com/api/v1
UPAYMENTS_API_KEY=NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL
UPAYMENTS_SECRET_KEY=sk_test_01a0a4b450b4c4738b586d7f33134d44
PUBLIC_BASE_URL=https://your-public-https-url.example.com
PORT=3000
```

`PUBLIC_BASE_URL` must be reachable from the internet so UPayments can send webhooks. The shared sandbox keys send webhooks to any public `notificationUrl` you pass. While developing locally, use an HTTPS tunnel to your machine and put its URL here.

Keep your server clock synchronized (NTP): signatures are valid for only 1 minute.

## 4. Authentication

Every request needs these headers:

| Header | Value |
| :----- | :---- |
| `Authorization` | `Bearer {API Key}` |
| `X-Timestamp` | Current Unix time in seconds, e.g. `1766059200` |
| `X-Signature` | `Base64(HMAC-SHA256(X-Timestamp + METHOD + path + body, Secret Key (HMAC)))` |
| `Content-Type` | `application/json` |
| `Accept` | `application/json` |

* `path` is everything after `/api/v1/`, with no domain, including path parameters and the query string: `charge`, `get-payment-status/{track_id}`, `get-payment-status?session_id={session_id}`.
* `body` is the exact JSON string you send. Serialize the body **once** and use that same string to sign and to send. For `GET` requests it is an empty string.
* Create a new timestamp and signature for every request. A signature expires after 1 minute.
* The **Try It** panel on the API pages doesn't sign requests for you. Send signed test requests from your own code or from Postman (see [Testing with Postman](https://developers.upayments.com/reference/hmac-authentication#testing-with-postman)).

In the example, this is the `sign()` and `upayments()` pair:

```javascript Signing (from the example)
function sign(timestamp, method, path, body) {
  return crypto.createHmac('sha256', config.secretKey)
    .update(`${timestamp}${method}${path}${body}`, 'utf8')
    .digest('base64');
}
// in upayments(): body = JSON.stringify(payload) or '' for GET
//                 timestamp = Math.floor(Date.now() / 1000).toString()
```

Other languages: [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication).

## 5. Make your first API request

Start with a read-only request, so a mistake can't create anything: [Currency Rate List](https://developers.upayments.com/reference/currency-rate-list).

```bash
node server.js --first-request
```

```json Response (201)
{
  "status": true,
  "message": "Data received successfully",
  "data": {
    "currencyList": [
      { "currency": "KWD", "kwd_rate": "1.000" },
      { "currency": "SAR", "kwd_rate": "0.083" }
    ]
  }
}
```

If you get `401`, your signing is wrong; see [step 10](#10-handle-errors). Fix it here before going on.

## 6. Initiate a payment

When the customer checks out, store the order first, then call [Make Charge](https://developers.upayments.com/reference/addcharge) from your server:

```json POST /charge
{
  "order": {
    "id": "ORD17976069399179623",
    "description": "Quickstart order",
    "currency": "KWD",
    "amount": 20
  },
  "language": "en",
  "reference": { "id": "ORD17976069399179623" },
  "customer": { "name": "Test Customer", "email": "test@example.com", "mobile": "+96512345678" },
  "returnUrl": "https://your-public-https-url.example.com/payment/return",
  "cancelUrl": "https://your-public-https-url.example.com/payment/cancel",
  "notificationUrl": "https://your-public-https-url.example.com/webhooks/upayments"
}
```

```json Response (201)
{
  "status": true,
  "message": "Payment link generated successfully",
  "data": { "link": "https://..." }
}
```

* `order.id` is your own ID (max 50 characters) and comes back as `merchant_requested_order_id` in Get Payment Status and `requested_order_id` in the webhook. `reference.id` (max 35) is also yours.
* `amount` is a number of at least 0.001 KWD, with up to 3 decimal places.
* No `paymentGateway` is needed with a non-whitelabel key. With a whitelabel key, add `"paymentGateway": { "src": "knet" }` (or `cc`, `apple-pay`, and so on).
* Nothing has been charged yet. The response only means the payment was created.
* **Don't resend a charge automatically** if it fails or times out (25 seconds): every request creates a new payment, and a repeated `order.id` is not rejected.

## 7. Handle customer redirection

Redirect the customer's browser to `data.link`. After paying, UPayments sends the browser to:

* `returnUrl` when the payment is `CAPTURED`;
* `cancelUrl` for any other result.

The query string includes `track_id` (and `result`, `payment_id` and other fields). Use `track_id` to check the payment on your server (step 9) and show the customer a page. **Never mark the order paid because the customer reached `returnUrl`**: a redirect can be skipped, repeated or edited. In the example, the return and cancel pages call `verifyPayment()` and show whatever your server knows.

The payment link expires after 30 minutes by default (`paymentLinkExpiryInMinutes`).

## 8. Receive webhooks

UPayments sends a `POST` to your `notificationUrl` when the payment result changes. Your endpoint must:

1. read the raw body (`key=value&...`, values not URL-encoded, not JSON);
2. reject it (`401`) if `X-Timestamp` is more than 60 seconds old or `X-Signature` doesn't match `Base64(HMAC-SHA256(X-Timestamp + "POST" + NOTIFICATION_URL + raw body, Secret Key (HMAC)))`, where `NOTIFICATION_URL` is the full URL you sent;
3. store the event once under `track_id` + `result` + `isTerminalStatus`;
4. return `200` within 25 seconds, then process the event in the background.

UPayments does **not** retry a failed webhook, so step 9 is also your safety net. Full details, failure scenarios and handlers in six languages: [Webhook](https://developers.upayments.com/reference/webhook).

## 9. Verify payment status

Before you fulfill an order, confirm it on your server with [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus):

```text
GET /get-payment-status/{track_id}     (sign with path "get-payment-status/{track_id}" and an empty body)
```

```json Response (201), shortened
{
  "status": true,
  "message": "Response received successfully",
  "data": {
    "transaction": {
      "result": "CAPTURED",
      "isTerminalStatus": true,
      "track_id": "01a286542e2f8742f2d611678d6e4399v2",
      "merchant_requested_order_id": "202210101255255144669",
      "total_price": "20.000",
      "currency_type": "KWD"
    }
  }
}
```

Mark the order **paid** only when `result` is `CAPTURED`, `isTerminalStatus` is `true`, and the amount and currency match your order. If `isTerminalStatus` is `false`, the payment can still change (even after `FAILED` or `CANCELED`): keep waiting and check again. Once an order is final, never move it back.

Because webhooks aren't retried, run a reconciliation job that checks orders still awaiting payment. More: [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle) and [Payment State Reference](https://developers.upayments.com/reference/payment-states).

## 10. Handle errors

Error bodies always have a `message`; validation errors also have `errors` per field.

| HTTP | Example `message` | Usual cause | What to do |
| :--- | :---------------- | :---------- | :--------- |
| `401` | `Unauthorized` | Missing or wrong API Key (the sandbox returns `403` for a wrong key) | Check `Authorization: Bearer {API Key}` and the environment. |
| `401` | `INVALID_SIGNATURE`, missing signature headers | Signed with the wrong key, path or body; timestamp not in seconds; more than 1 minute old | Sign the exact body you send, with the path after `/api/v1/` and the Secret Key (HMAC). |
| `403` | `Not a valid API request` | The request isn't allowed for your key or this transaction. The sandbox also returns this for a wrong API Key | Check the endpoint, your key's mode (whitelabel or not) and the transaction's state. |
| `404` | `Transaction not found` | Wrong `track_id` or order ID | Use the `track_id` from the redirect, webhook or status response. |
| `422` | field messages in `errors` | A field is missing or invalid | Fix the field named in `errors`, then create a new request. |
| `429` | | More than 800 requests per minute | Back off exponentially. |
| No response | | Network error or 25-second timeout | No payment link was returned, so create a new charge when the customer tries again. |

Card declines (wrong card, insufficient funds and so on) are not API errors: they arrive as a payment `result`. See [Decline codes](https://developers.upayments.com/reference/decline-codes) and [Possible Gateway Responses](https://developers.upayments.com/reference/possible-gateway-responses).

## 11. Test the integration

Use the sandbox keys and the [test cards](https://developers.upayments.com/reference/test-cards) (KNET and credit cards only; Apple Pay, Google Pay and Samsung Pay can't be tested with test cards). Run each case and check your order status:

| Test | Expected result in your system |
| :--- | :----------------------------- |
| Pay with a successful test card | Webhook received; order **paid** once, even if the webhook arrives twice. |
| Pay with a failing test card | Order still **awaiting payment** until the result is terminal. |
| Cancel on the payment page | Customer lands on your cancel page; order not paid. |
| Leave the link unpaid until it expires | Terminal `NOT CAPTURED`; order **payment failed**. |
| Stop your webhook endpoint, then pay | No webhook; your reconciliation job finds the result with Get Payment Status. |
| Send a webhook with a changed body or old timestamp | Your endpoint returns `401`. |
| Open the return URL with a made-up `track_id` | Order not changed. |
| Sign with the wrong secret | API returns `401`; your code logs it and doesn't retry in a loop. |

## 12. Move to production

1. Make sure your UPayments account is verified (KYC) and the features you use are enabled.
2. Change the base URL to `https://uapi.upayments.com/api/v1`.
3. Replace the API Key and Secret Key (HMAC) with your production keys from **Payment Gateway Details → Merchant API Detail**.
4. Use a public HTTPS `notificationUrl`, `returnUrl` and `cancelUrl` on your production domain.
5. If you use whitelabel, ask your UPayments Account Manager to activate it for your production key.
6. Make a small real payment, check it in the UPayments Dashboard under **Invoices**, and refund it if needed.

Test cards don't work in production. Full list: [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist).

## Complete example

One file that implements steps 3–10. It needs Node.js 18 or later and Express (`npm install express`). Start it with `node server.js`, then send a `POST` to `/checkout` from a browser form or with `curl -X POST https://your-public-https-url.example.com/checkout`.

We ran this example end to end against a test server that checks API keys and signatures the way this guide describes: the first request, a charge, the redirect, a signed webhook, the status check and the final **paid** order. Its charge request matches the Make Charge schema in the API reference. It keeps orders in memory to stay short: use your database in a real integration.

```javascript server.js
// UPayments sandbox quickstart: one file, Node.js 18+ and Express.
// npm install express
// Run: node server.js            (starts the shop on PUBLIC_BASE_URL)
//      node server.js --first-request   (step 5: one signed GET request, then exit)
const crypto = require('crypto');
const express = require('express');

// ---------------------------------------------------------------- 3. Configuration
const config = {
  baseUrl: process.env.UPAYMENTS_BASE_URL || 'https://sandboxapi.upayments.com/api/v1',
  apiKey: process.env.UPAYMENTS_API_KEY,          // API Key (Bearer token)
  secretKey: process.env.UPAYMENTS_SECRET_KEY,    // Secret Key (HMAC)
  publicBaseUrl: process.env.PUBLIC_BASE_URL,     // public HTTPS URL of this server, e.g. https://shop.example.com
  port: Number(process.env.PORT || 3000),
};
for (const [name, value] of Object.entries(config)) {
  if (value === undefined || value === '') throw new Error(`Missing configuration: ${name}`);
}
const NOTIFICATION_URL = `${config.publicBaseUrl}/webhooks/upayments`;

// ---------------------------------------------------------------- 4. Authentication (HMAC)
function sign(timestamp, method, path, body) {
  // timestamp + HTTP method + path after /api/v1/ + raw body ('' for GET)
  return crypto.createHmac('sha256', config.secretKey)
    .update(`${timestamp}${method}${path}${body}`, 'utf8')
    .digest('base64');
}

class UPaymentsError extends Error {
  constructor(httpStatus, body, message) {
    super(message || (body && body.message) || `UPayments HTTP ${httpStatus}`);
    this.httpStatus = httpStatus; // 0 = no response (network error or timeout)
    this.body = body;
  }
}

async function upayments(method, path, payload) {
  const body = payload === undefined ? '' : JSON.stringify(payload); // serialize once: sign and send the same string
  const timestamp = Math.floor(Date.now() / 1000).toString();        // fresh for every request (valid 1 minute)
  let response;
  try {
    response = await fetch(`${config.baseUrl}/${path}`, {
      method,
      headers: {
        Authorization: `Bearer ${config.apiKey}`,
        'X-Timestamp': timestamp,
        'X-Signature': sign(timestamp, method, path, body),
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: method === 'GET' ? undefined : body,
      signal: AbortSignal.timeout(25000), // UPayments requests time out after 25 seconds
    });
  } catch (err) {
    throw new UPaymentsError(0, null, `No response from UPayments: ${err.message}`);
  }
  const text = await response.text();
  let json = null;
  try { json = JSON.parse(text); } catch { /* not JSON */ }
  // 10. Errors: 4xx bodies have a "message"; validation errors (422) also have "errors".
  if (!response.ok || (json && json.status === false)) {
    throw new UPaymentsError(response.status, json, json && json.message);
  }
  return json;
}

// ---------------------------------------------------------------- Orders (replace with your database)
const orders = new Map();      // orderId -> order
const events = new Set();      // webhook event keys already stored

function newOrderId() { return `ORD${Date.now()}${crypto.randomInt(1000, 9999)}`; } // max 50 characters

// ---------------------------------------------------------------- 9. Verify payment status on the server
async function verifyPayment(trackId) {
  const res = await upayments('GET', `get-payment-status/${encodeURIComponent(trackId)}`);
  const t = res.data.transaction;
  const order = orders.get(t.merchant_requested_order_id); // the order.id you sent
  if (!order) return null;

  order.trackId = trackId;
  order.lastResult = t.result;
  if (order.status !== 'awaiting_payment') return order;   // terminal guard: never move a finished order back
  if (t.isTerminalStatus !== true) return order;           // not final yet: keep waiting

  const amountMatches = Number(t.total_price) === order.amount && t.currency_type === order.currency;
  if (t.result === 'CAPTURED' && amountMatches) {
    order.status = 'paid';                                  // fulfil the order here, once
  } else if (t.result === 'CAPTURED') {
    order.status = 'needs_review';                          // paid, but not the amount you expected
  } else {
    order.status = 'payment_failed';                        // e.g. NOT CAPTURED after the link expired
  }
  return order;
}

// ---------------------------------------------------------------- Web server
const app = express();

// 6. Initiate a payment: create the order, call POST /charge, redirect to data.link.
app.post('/checkout', express.json(), async (req, res) => {
  const order = { id: newOrderId(), amount: 20, currency: 'KWD', status: 'awaiting_payment', createdAt: Date.now() };
  orders.set(order.id, order);
  try {
    const charge = await upayments('POST', 'charge', {
      order: { id: order.id, description: 'Quickstart order', currency: order.currency, amount: order.amount },
      language: 'en',
      reference: { id: order.id },
      customer: { name: 'Test Customer', email: 'test@example.com', mobile: '+96512345678' },
      returnUrl: `${config.publicBaseUrl}/payment/return`,
      cancelUrl: `${config.publicBaseUrl}/payment/cancel`,
      notificationUrl: NOTIFICATION_URL,
    });
    // 7. Customer redirection: send the browser to the payment page.
    return res.redirect(303, charge.data.link);
  } catch (err) {
    order.status = 'charge_error';
    // Don't resend a charge automatically: each request creates a new payment.
    console.error('Charge failed', err.httpStatus, err.message, err.body && err.body.errors);
    return res.status(502).send('Payment could not be started. Please try again.');
  }
});

// 7. Return and cancel pages: show the customer a result. Never mark the order paid from the redirect itself.
async function resultPage(req, res) {
  const trackId = req.query.track_id;
  let order = null;
  if (trackId) {
    try { order = await verifyPayment(trackId); } catch (err) { console.error('Status check failed', err.message); }
  }
  const status = order ? order.status : 'unknown';
  const text = status === 'paid' ? 'Thank you, your payment was received.'
    : status === 'payment_failed' ? 'Your payment was not completed.'
    : 'We are confirming your payment. This page will update shortly.';
  res.send(`<p>${text}</p>`);
}
app.get('/payment/return', resultPage);
app.get('/payment/cancel', resultPage);

// 8. Receive webhooks: check timestamp and signature on the raw body, store once, reply 200, process afterwards.
app.post('/webhooks/upayments', express.text({ type: '*/*' }), (req, res) => {
  const rawBody = typeof req.body === 'string' ? req.body : '';
  const timestamp = req.get('X-Timestamp') || '';
  const signature = req.get('X-Signature') || '';
  const fresh = Math.abs(Date.now() / 1000 - Number(timestamp)) <= 60;
  const expected = crypto.createHmac('sha256', config.secretKey)
    .update(`${timestamp}POST${NOTIFICATION_URL}${rawBody}`, 'utf8').digest('base64');
  const valid = fresh && signature.length === expected.length &&
    crypto.timingSafeEqual(Buffer.from(signature), Buffer.from(expected));
  if (!valid) return res.status(401).send('invalid signature');

  const event = {};
  for (const pair of rawBody.split('&')) {           // values are not URL-encoded: don't URL-decode
    const i = pair.indexOf('=');
    if (i > 0) event[pair.slice(0, i)] = pair.slice(i + 1);
  }
  const key = `${event.track_id}:${event.result}:${event.isTerminalStatus}`;
  if (!events.has(key)) {
    events.add(key);
    // Business processing happens after the response; it confirms with Get Payment Status.
    setImmediate(() => verifyPayment(event.track_id).catch((err) => console.error('Webhook processing failed', err.message)));
  }
  res.status(200).send('OK');                          // receipt only, not "order paid"
});

app.get('/orders/:id', (req, res) => {
  const order = orders.get(req.params.id);
  return order ? res.json(order) : res.status(404).json({ message: 'Not found' });
});

// 9. Reconciliation: webhooks are not retried, so check orders that are still waiting.
setInterval(async () => {
  for (const order of orders.values()) {
    if (order.status === 'awaiting_payment' && order.trackId) {
      await verifyPayment(order.trackId).catch((err) => console.error('Reconciliation failed', err.message));
    }
  }
}, 5 * 60 * 1000).unref();

// ---------------------------------------------------------------- 5. First API request
async function firstRequest() {
  const res = await upayments('GET', 'get-currency-rate-list');
  console.log(res.message, res.data.currencyList.slice(0, 3));
}

if (process.argv.includes('--first-request')) {
  firstRequest().catch((err) => { console.error(err.httpStatus, err.message); process.exit(1); });
} else {
  app.listen(config.port, () => console.log(`Shop listening on ${config.port}, webhooks at ${NOTIFICATION_URL}`));
}

module.exports = { sign, upayments, verifyPayment, orders };
```

## Next steps

* Saved cards: [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken), [Add Card](https://developers.upayments.com/reference/addcard)
* Hold then charge: [Authorization](https://developers.upayments.com/reference/authorization)
* Refunds: [Create Refund](https://developers.upayments.com/reference/refund)
* Rules for AI coding agents: [Guide for AI Coding Agents](https://developers.upayments.com/reference/ai-agent-guide)
