---
title: Webhook
excerpt: 'Everything about UPayments webhooks - events, payload, signature verification, replay protection, retries, duplicates, ordering, response rules, failure scenarios and tested handler code.'
deprecated: false
hidden: false
metadata:
  title: UPayments Webhooks
  description: 'How to receive UPayments webhooks securely - events, payload fields, X-Timestamp and X-Signature verification, replay protection, no retries, duplicate and out-of-order handling, response rules, failure scenarios and handler code in Node.js, Python, PHP, Java, Go and Ruby.'
  robots: index
next:
  description: ''
---
UPayments sends a webhook (a server-to-server `POST`) to your server when a payment's result changes. This page covers everything you need to receive it safely. The short version:

1. Read the **raw** body, check that `X-Timestamp` is less than 1 minute old, verify `X-Signature`, and reject anything that doesn't match.
2. Store the event once, keyed on `track_id` + `result` + `isTerminalStatus`, and return **HTTP 200** well within 25 seconds.
3. Update your order in a separate step, only from a **terminal** result, and never move it backwards.
4. UPayments does **not** retry, so reconcile with [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus).

## Events

UPayments webhooks have no separate event-type field. What happened is in `result` and `isTerminalStatus`.

| Event | Sent to | When | Payload |
| :---- | :------ | :--- | :------ |
| **Payment notification** | The `notificationUrl` in your [Make Charge](https://developers.upayments.com/reference/addcharge) or [Authorize](https://developers.upayments.com/reference/authorize) request | A payment succeeds, fails or errors; an intermediate status (for example `AUTHENTICATION_INITIATED`) before the final one (`PENDING` is never sent in a webhook; it appears only in Get Payment Status); the payment link expires (`NOT CAPTURED`, terminal). [Capture](https://developers.upayments.com/reference/capture) and [Void](https://developers.upayments.com/reference/void) also send it. [Auto Deduct](https://developers.upayments.com/reference/autodeduct) payments don't send webhooks; use Get Payment Status. | Documented below. |
| **Refund notification** | The `notifyUrl` in your refund request (single, multi-merchant or bulk) | A refund is processed. | Same format, fields and signature as the payment notification. When you verify the signature, use the `notifyUrl` you sent in place of `notificationUrl`. Confirm the result with [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) or [Get Multi-merchant Refund Status](https://developers.upayments.com/reference/checkrefundstatus). |

Every `result` value and how it can change is listed in [Payment State Reference](https://developers.upayments.com/reference/payment-states).

## Delivery format

| Item | Value |
| :--- | :---- |
| Method | `POST` |
| URL | Your `notificationUrl`, exactly as you sent it |
| Body | `key=value` pairs joined with `&`. Values are **not URL-encoded** (spaces and JSON appear as-is). **Not JSON.** |
| Sent from | `upayments.com` subdomains. No fixed IP list is published, so rely on the signature, not on the source address. |
| `X-Timestamp` header | Unix time in UTC seconds, used in the signature |
| `X-Signature` header | Base64-encoded HMAC-SHA256 signature of the request |

```text Raw webhook body (example)
payment_id=100634810000011880&result=CANCELED&post_date=&tran_id=&ref=&track_id=01a2745aa38a88a034ff31bb30639a1bv2&auth=&order_id=01a2745aa38a88a034ff31bb30639a1a&requested_order_id=202210101255255144669&refund_order_id=01a2745aa38a88a034ff31bb30639a1a&invoice_id=6135011&payment_type=knet&payment_method=knet&transaction_date=2026-12-14 14:40:39&receipt_id=01a2745aa38a88a034ff31bb30639a1a&gateway_response={"result":"CANCELED","responseCode":null,"gatewayCode":"CANCELED","acquirerCode":null,"acquirerMessage":"CANCELED","gatewayRecommendation":null}&gateway_source=KNET&trn_udf=User define data&isTerminalStatus=0
```

The same body, parsed:

```json Parsed fields
{
  "payment_id": "100634810000011880",
  "result": "CANCELED",
  "post_date": "",
  "tran_id": "",
  "ref": "",
  "track_id": "01a2745aa38a88a034ff31bb30639a1bv2",
  "auth": "",
  "order_id": "01a2745aa38a88a034ff31bb30639a1a",
  "requested_order_id": "202210101255255144669",
  "refund_order_id": "01a2745aa38a88a034ff31bb30639a1a",
  "invoice_id": "6135011",
  "payment_type": "knet",
  "payment_method": "knet",
  "transaction_date": "2026-12-14 14:40:39",
  "receipt_id": "01a2745aa38a88a034ff31bb30639a1a",
  "gateway_response": "{\"result\":\"CANCELED\",\"responseCode\":null,\"gatewayCode\":\"CANCELED\",\"acquirerCode\":null,\"acquirerMessage\":\"CANCELED\",\"gatewayRecommendation\":null}",
  "gateway_source": "KNET",
  "trn_udf": "User define data",
  "isTerminalStatus": "0"
}
```

### Fields

All values arrive as plain strings and are **not URL-encoded**. Empty values are sent as `key=` (for example `post_date=`).

**Parsing the body.** Because values aren't URL-encoded, don't use a standard form parser (`URLSearchParams`, `parse_qsl`, `parse_str`, `url.ParseQuery`, `decode_www_form`): it would turn a `+` into a space and decode `%` sequences. Split the body on `&`, then split each pair on the **first** `=` only, and keep the value exactly as received. The handler examples below do this. Avoid `&` in `customerExtraData`, because it is returned unencoded in `trn_udf`.

| Field | Meaning |
| :---- | :------ |
| `result` | The payment result, e.g. `CAPTURED`, `NOT CAPTURED`, `CANCELED`. See [Payment State Reference](https://developers.upayments.com/reference/payment-states). |
| `isTerminalStatus` | `1` when the result is final, `0` when it can still change. See [Terminal status](#terminal-status-isterminalstatus). |
| `track_id` | UPayments track ID. Pass it to Get Payment Status. |
| `order_id` | UPayments order ID. |
| `requested_order_id` | The `order.id` you sent. Use it to find your order. |
| `refund_order_id` | Same value as `order_id`. You can pass either as `orderId` in [Create Refund](https://developers.upayments.com/reference/refund). |
| `invoice_id` | UPayments invoice ID. |
| `payment_id` | Gateway payment ID. |
| `tran_id` | Gateway transaction ID. |
| `payment_type`, `payment_method` | Payment method, e.g. `knet`. |
| `gateway_source` | Gateway, e.g. `KNET`. |
| `gateway_response` | The gateway's response, as a **JSON string**. Parse it separately if you need it. |
| `transaction_date` | Transaction date and time. |
| `trn_udf` | The `customerExtraData` you sent, unchanged. |
| `auth`, `ref`, `post_date`, `receipt_id` | Additional gateway references. Store them with the event. |

## Signature verification

Every payment and refund webhook carries `X-Timestamp` and `X-Signature`. Verify the signature **before** you trust or store anything from the request.

**Algorithm**

```text String to sign
X-Timestamp + "POST" + NOTIFICATION_URL + RAW_BODY
```

```text Expected signature
Base64( HMAC-SHA256( key = Secret Key (HMAC), message = string to sign ) )
```

1. Read `X-Timestamp`, `X-Signature` and the raw body exactly as received. Don't parse and re-encode the body.
2. Build the string to sign. `NOTIFICATION_URL` is the full URL starting with `https://` (or `http://`), **not** the relative path used to sign your API requests.
3. Compute the expected signature with your Secret Key (HMAC) and Base64-encode it.
4. Compare it with `X-Signature` using a **constant-time** comparison. If they differ, return `401` and stop.

**Avoid these mistakes**

* **Rebuilding the URL from the request.** Behind a load balancer or proxy, the scheme, host or port your server sees can differ from the URL UPayments called. Use the exact `notificationUrl` you sent (including any query string), stored in configuration.
* **Parsing the body first.** Frameworks that parse form bodies (`express.urlencoded()`, `$_POST`, `request.form`) can change the text. Read the raw body first.
* **URL-decoding the values.** They aren't encoded; decoding changes `+` and `%` characters.
* **Using the API Key.** Sign with the Secret Key (HMAC), not the API Key.
* **Plain string comparison.** Use `timingSafeEqual`, `hmac.compare_digest`, `hash_equals`, `MessageDigest.isEqual`, `hmac.Equal` or `secure_compare`.

More detail and verification-only functions: [Validating Incoming Webhook Signatures](https://developers.upayments.com/reference/validating-incoming-webhook-signatures).

## Timestamp validation

`X-Timestamp` is the time UPayments signed the webhook, and it is part of the signed string, so it can't be changed without breaking the signature. **A webhook signature is valid for 1 minute.**

* Reject a webhook whose `X-Timestamp` is more than 60 seconds away from your server's time, and return `401`.
* Keep your server clock synchronized (NTP); a drifting clock rejects genuine webhooks.
* Log every rejection. UPayments does not resend the webhook, so recover the result with Get Payment Status.

## Replay protection

A valid webhook could be captured and sent to you again. Combine these protections:

1. **Signature.** A replayed request can only repeat a genuine webhook; it can't change any field or its timestamp.
2. **Event key.** Store each event under a unique key `track_id` + `result` + `isTerminalStatus`. A replayed or duplicate event hits the same key and is ignored.
3. **Terminal guard.** Once an order has a terminal result, ignore any later non-terminal or older event for it.
4. **1-minute window.** A webhook older than 60 seconds is rejected, which stops replays after that window.

## Retries

**UPayments does not retry a webhook.** If your endpoint is down, times out or returns an error, that notification is lost. Your safety net is [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus): call it for any order that has no terminal result after its payment link has expired, and before fulfilling an order you are unsure about.

## Duplicates

You can receive more than one webhook for the same payment, for example an intermediate status (`AUTHENTICATION_INITIATED`) and then the final one. You can also receive the same event twice.

* Don't treat `track_id` alone as the event identity: the final result arrives with the same `track_id` as the intermediate one. Use `track_id` + `result` + `isTerminalStatus`.
* Make every business action idempotent: fulfill an order once, send one confirmation email, and so on.

## Ordering

Don't rely on webhooks arriving in order. Design your handler so that:

* a terminal result is never overwritten by a non-terminal one;
* an older event that arrives late is ignored if the order already has a terminal result;
* when in doubt, the latest answer from Get Payment Status wins.

## Response requirements

* Return **HTTP 200** once the event is stored, including for a duplicate you already processed.
* Return **401** for an invalid or missing signature, or an expired `X-Timestamp`.
* Respond well within **25 seconds**: store the event and return. Do slow work (database updates, emails, calls to UPayments) in a background job.

## Timeout expectations

UPayments waits **25 seconds** for your response, then times out. Aim to respond within a few seconds by storing the event and processing it afterwards. A timed-out notification is not resent; your reconciliation job will pick the result up from Get Payment Status.

## Failure scenarios

| Scenario | What you see | What to do |
| :------- | :----------- | :--------- |
| Your endpoint is down or returns an error | No webhook arrives; it is not resent | Reconcile with Get Payment Status (scheduled job). |
| Your endpoint takes more than 25 seconds | UPayments times out; the webhook is not resent | Respond before processing; reconcile with Get Payment Status. |
| `X-Timestamp` older than 1 minute | Your age check fails | Return `401`. Check your server clock (NTP), then get the result from Get Payment Status. |
| Signature doesn't match | Your check fails | Return `401`. Check that you use the exact `notificationUrl`, the raw body and the Secret Key (HMAC). Get the real result from Get Payment Status. |
| Same event received twice | Same event key | Return `200` and do nothing. |
| Intermediate then final result | Two events, same `track_id` | Store both; only the terminal one changes the order. |
| Late or out-of-order event | Non-terminal event after a terminal one | Ignore it; return `200`. |
| Webhook says one thing, redirect another | Redirect to `cancelUrl`, webhook `CAPTURED` | The verified webhook or Get Payment Status wins. |
| Webhook arrives, customer never returns | No redirect | Nothing extra; the verified webhook is enough. |
| `CAPTURED` for an order you already canceled | Late capture | Refund with `requireApproval: 0`. |
| Your processing fails after you returned 200 | Event stored, order not updated | Retry the background job from the stored event; it is idempotent. |
| Body parsed before verification | Signature always fails | Read the raw body before any form parser. |
| Values decoded with a form parser | `+` turns into a space, `%` sequences change | Split on `&` and the first `=` without decoding. |

## Secure processing architecture

```mermaid
flowchart LR
    U[UPayments] -- "POST notificationUrl<br/>X-Timestamp, X-Signature" --> R[Webhook endpoint]
    R --> V{"Timestamp < 1 min<br/>and signature valid?"}
    V -- No --> X[401, log]
    V -- Yes --> S[("Event store<br/>unique key: track_id + result + isTerminalStatus")]
    S --> A[200 OK]
    S --> Q[Queue]
    Q --> W[Worker]
    W --> C{"isTerminalStatus = 1?"}
    C -- No --> N[Record only]
    C -- Yes --> G["Optional: confirm with<br/>GET /get-payment-status/{track_id}"]
    G --> O[("Orders<br/>state machine, terminal guard")]
    O --> F[Fulfill once]
    J[Reconciliation job] -- "orders without a terminal result" --> G
```

* **Endpoint:** verifies, stores, acknowledges. It does no business logic.
* **Event store:** keeps every raw event under a unique key, for idempotency and audit.
* **Worker:** applies the event to the order. Only terminal results change the order, and a terminal order never moves back.
* **Reconciliation job:** calls Get Payment Status for orders that are still waiting, because webhooks are not retried.
* **Secrets:** the Secret Key (HMAC) stays on the server, in environment variables or a secrets vault.

## Why processing must be idempotent

The same notification can reach you more than once, and you may run your own processing again after a failure. If processing isn't idempotent, a duplicate can ship an order twice, send two confirmation emails, or overwrite a successful payment with an older status. Idempotent processing means that applying the same event once or ten times leaves your system in the same state:

* store events under a unique key and skip ones you already have;
* make order updates conditional (for example "set to *paid* only if not already *paid*");
* tie side effects (shipping, emails) to the order's state change, not to the webhook.

## Receipt vs. business processing

These are two different moments. Track them separately.

| | Webhook receipt | Business processing |
| :- | :-------------- | :------------------ |
| What it means | A genuine notification arrived and was stored. | Your order was updated and fulfilled. |
| When | Inside the HTTP request. | Afterwards, in a background job. |
| Signal | You return HTTP 200. | Your order status changes (e.g. *paid*). |
| Depends on | Signature check, event storage. | A **terminal** result, and optionally Get Payment Status. |
| On failure | Return an error; the webhook is lost (no retries). | Retry the job from the stored event. |

Returning 200 only means you received the event. It does **not** mean the payment succeeded or that the order is paid: a `FAILED` or intermediate event also gets a 200.

## Handler examples

Each example checks the 1-minute timestamp window, verifies the signature on the raw body, parses the body without URL-decoding, stores the event once, and returns 200. Each one was tested with the example body above: a correctly signed request returns 200 (also when repeated), and a changed body, a wrong signature, missing headers or a timestamp older than 1 minute return 401.

Set two environment variables: `UPAYMENTS_SECRET_KEY` (your Secret Key (HMAC)) and `UPAYMENTS_NOTIFICATION_URL` (the exact `notificationUrl` you send in your requests).

```javascript Node.js (Express)
// npm install express
const express = require('express');
const crypto = require('crypto');

const SECRET = process.env.UPAYMENTS_SECRET_KEY;            // Secret Key (HMAC)
const NOTIFICATION_URL = process.env.UPAYMENTS_NOTIFICATION_URL; // exactly the notificationUrl you sent

const MAX_AGE_SECONDS = 60; // UPayments signatures are valid for 1 minute

function isValidSignature(timestamp, signature, rawBody) {
  if (!timestamp || !signature) return false;
  const age = Math.abs(Date.now() / 1000 - Number(timestamp));
  if (!Number.isFinite(age) || age > MAX_AGE_SECONDS) return false;
  const payload = timestamp + 'POST' + NOTIFICATION_URL + rawBody;
  const expected = crypto.createHmac('sha256', SECRET).update(payload, 'utf8').digest('base64');
  const a = Buffer.from(expected);
  const b = Buffer.from(signature);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

// Values are NOT URL-encoded, so don't use URLSearchParams (it turns '+' into a space).
// Split on '&', then on the first '=' only.
function parseBody(rawBody) {
  const event = {};
  for (const pair of rawBody.split('&')) {
    const i = pair.indexOf('=');
    if (i > 0) event[pair.slice(0, i)] = pair.slice(i + 1);
  }
  return event;
}

const app = express();

// Read the body as raw text. Do not use express.urlencoded() on this route.
app.post('/webhooks/upayments', express.text({ type: '*/*' }), async (req, res) => {
  const rawBody = typeof req.body === 'string' ? req.body : '';
  if (!isValidSignature(req.get('X-Timestamp'), req.get('X-Signature'), rawBody)) {
    return res.status(401).send('invalid signature');
  }

  const event = parseBody(rawBody);
  const eventKey = `${event.track_id}:${event.result}:${event.isTerminalStatus}`;

  // 1. Store the event once (unique index on eventKey). A duplicate is not an error.
  const isNew = await saveEventIfNew(eventKey, rawBody);
  // 2. Process it outside the request (queue / background job).
  if (isNew) await enqueue(eventKey);
  // 3. Acknowledge receipt. This is not the same as "order updated".
  return res.status(200).send('OK');
});

// --- replace with your database and queue ---
const seen = new Set();
async function saveEventIfNew(key) { if (seen.has(key)) return false; seen.add(key); return true; }
async function enqueue(key) { /* hand off to a worker */ }

app.listen(process.env.PORT || 3000);
```
```python Python (Flask)
# pip install flask
import base64, hashlib, hmac, os, time
from flask import Flask, request

SECRET = os.environ["UPAYMENTS_SECRET_KEY"]                 # Secret Key (HMAC)
NOTIFICATION_URL = os.environ["UPAYMENTS_NOTIFICATION_URL"]  # exactly the notificationUrl you sent

MAX_AGE_SECONDS = 60  # UPayments signatures are valid for 1 minute

app = Flask(__name__)

def is_valid_signature(timestamp: str, signature: str, raw_body: str) -> bool:
    if not timestamp or not signature:
        return False
    try:
        if abs(time.time() - int(timestamp)) > MAX_AGE_SECONDS:
            return False
    except ValueError:
        return False
    payload = f"{timestamp}POST{NOTIFICATION_URL}{raw_body}"
    digest = hmac.new(SECRET.encode(), payload.encode(), hashlib.sha256).digest()
    expected = base64.b64encode(digest).decode()
    return hmac.compare_digest(expected, signature)

def parse_body(raw_body: str) -> dict:
    # Values are NOT URL-encoded, so don't use parse_qsl (it turns '+' into a space).
    # Split on '&', then on the first '=' only.
    return dict(pair.split("=", 1) for pair in raw_body.split("&") if "=" in pair)

@app.post("/webhooks/upayments")
def upayments_webhook():
    raw_body = request.get_data(as_text=True)  # raw body, read before any form parsing
    if not is_valid_signature(request.headers.get("X-Timestamp", ""),
                              request.headers.get("X-Signature", ""), raw_body):
        return "invalid signature", 401

    event = parse_body(raw_body)
    event_key = f"{event.get('track_id')}:{event.get('result')}:{event.get('isTerminalStatus')}"

    if save_event_if_new(event_key, raw_body):  # unique index on event_key
        enqueue(event_key)                       # process outside the request
    return "OK", 200                             # receipt acknowledged, not "order updated"

# --- replace with your database and queue ---
_seen = set()
def save_event_if_new(key, raw):
    if key in _seen:
        return False
    _seen.add(key)
    return True
def enqueue(key):
    pass

if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 3000)))
```
```php PHP
<?php
// Plain PHP endpoint, e.g. https://yourdomain.com/webhooks/upayments.php
$secret          = getenv('UPAYMENTS_SECRET_KEY');        // Secret Key (HMAC)
$notificationUrl = getenv('UPAYMENTS_NOTIFICATION_URL');  // exactly the notificationUrl you sent

function isValidSignature(string $secret, string $url, string $timestamp, string $signature, string $rawBody): bool {
    if ($timestamp === '' || $signature === '') return false;
    if (!ctype_digit($timestamp) || abs(time() - (int)$timestamp) > 60) return false; // valid for 1 minute
    $payload  = $timestamp . 'POST' . $url . $rawBody;
    $expected = base64_encode(hash_hmac('sha256', $payload, $secret, true));
    return hash_equals($expected, $signature);
}

$rawBody   = file_get_contents('php://input');            // raw body; don't rely on $_POST
$timestamp = $_SERVER['HTTP_X_TIMESTAMP'] ?? '';
$signature = $_SERVER['HTTP_X_SIGNATURE'] ?? '';

if (!isValidSignature($secret, $notificationUrl, $timestamp, $signature, $rawBody)) {
    http_response_code(401);
    exit('invalid signature');
}

// Values are NOT URL-encoded, so don't use parse_str() (it turns '+' into a space).
// Split on '&', then on the first '=' only.
$event = [];
foreach (explode('&', $rawBody) as $pair) {
    $parts = explode('=', $pair, 2);
    if (count($parts) === 2) $event[$parts[0]] = $parts[1];
}
$eventKey = ($event['track_id'] ?? '') . ':' . ($event['result'] ?? '') . ':' . ($event['isTerminalStatus'] ?? '');

if (saveEventIfNew($eventKey, $rawBody)) {   // unique index on event_key
    enqueue($eventKey);                       // process outside the request
}
http_response_code(200);                      // receipt acknowledged, not "order updated"
echo 'OK';

// --- replace with your database and queue ---
function saveEventIfNew(string $key, string $raw): bool { return true; }
function enqueue(string $key): void {}
```
```java Java
// Java 17+, no dependencies (JDK HttpServer). The same verification works in Spring:
// read the body with @RequestBody String rawBody.
import com.sun.net.httpserver.HttpServer;
import com.sun.net.httpserver.HttpExchange;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class Webhook {
    static final String SECRET = System.getenv("UPAYMENTS_SECRET_KEY");                 // Secret Key (HMAC)
    static final String NOTIFICATION_URL = System.getenv("UPAYMENTS_NOTIFICATION_URL"); // exactly the notificationUrl you sent
    static final Set<String> seen = ConcurrentHashMap.newKeySet(); // replace with a database

    static boolean isValidSignature(String timestamp, String signature, String rawBody) throws Exception {
        if (timestamp == null || signature == null) return false;
        long ts;
        try { ts = Long.parseLong(timestamp); } catch (NumberFormatException e) { return false; }
        if (Math.abs(System.currentTimeMillis() / 1000 - ts) > 60) return false; // valid for 1 minute
        String payload = timestamp + "POST" + NOTIFICATION_URL + rawBody;
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(SECRET.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
        String expected = Base64.getEncoder().encodeToString(mac.doFinal(payload.getBytes(StandardCharsets.UTF_8)));
        return MessageDigest.isEqual(expected.getBytes(StandardCharsets.UTF_8), signature.getBytes(StandardCharsets.UTF_8));
    }

    // Values are NOT URL-encoded: split on '&', then on the first '=' only. Don't URL-decode.
    static Map<String, String> parseForm(String body) {
        Map<String, String> m = new HashMap<>();
        for (String pair : body.split("&")) {
            int i = pair.indexOf('=');
            if (i < 0) continue;
            m.put(pair.substring(0, i), pair.substring(i + 1));
        }
        return m;
    }

    static void handle(HttpExchange ex) throws java.io.IOException {
        try {
            String rawBody = new String(ex.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
            if (!isValidSignature(ex.getRequestHeaders().getFirst("X-Timestamp"),
                                  ex.getRequestHeaders().getFirst("X-Signature"), rawBody)) {
                respond(ex, 401, "invalid signature");
                return;
            }
            Map<String, String> event = parseForm(rawBody);
            String eventKey = event.get("track_id") + ":" + event.get("result") + ":" + event.get("isTerminalStatus");
            if (seen.add(eventKey)) {            // unique index on event_key in a real database
                // enqueue(eventKey): process outside the request
            }
            respond(ex, 200, "OK");              // receipt acknowledged, not "order updated"
        } catch (Exception e) {
            respond(ex, 500, "error");
        }
    }

    static void respond(HttpExchange ex, int code, String body) throws java.io.IOException {
        byte[] b = body.getBytes(StandardCharsets.UTF_8);
        ex.sendResponseHeaders(code, b.length);
        ex.getResponseBody().write(b);
        ex.close();
    }

    public static void main(String[] args) throws Exception {
        int port = Integer.parseInt(System.getenv().getOrDefault("PORT", "3000"));
        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/webhooks/upayments", Webhook::handle);
        server.start();
    }
}
```
```go Go
package main

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
	"io"
	"net/http"
	"os"
	"strconv"
	"strings"
	"sync"
	"time"
)

var (
	secret          = os.Getenv("UPAYMENTS_SECRET_KEY")       // Secret Key (HMAC)
	notificationURL = os.Getenv("UPAYMENTS_NOTIFICATION_URL") // exactly the notificationUrl you sent
	seen            sync.Map                                   // replace with a database
)

func isValidSignature(timestamp, signature, rawBody string) bool {
	if timestamp == "" || signature == "" {
		return false
	}
	ts, err := strconv.ParseInt(timestamp, 10, 64)
	if err != nil {
		return false
	}
	if age := time.Now().Unix() - ts; age > 60 || age < -60 { // valid for 1 minute
		return false
	}
	mac := hmac.New(sha256.New, []byte(secret))
	mac.Write([]byte(timestamp + "POST" + notificationURL + rawBody))
	expected := base64.StdEncoding.EncodeToString(mac.Sum(nil))
	return hmac.Equal([]byte(expected), []byte(signature))
}

// Values are NOT URL-encoded, so don't use url.ParseQuery (it turns '+' into a space).
// Split on '&', then on the first '=' only.
func parseBody(rawBody string) map[string]string {
	event := map[string]string{}
	for _, pair := range strings.Split(rawBody, "&") {
		if k, v, ok := strings.Cut(pair, "="); ok {
			event[k] = v
		}
	}
	return event
}

func webhook(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	body, err := io.ReadAll(r.Body) // raw body; don't call r.ParseForm() first
	if err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}
	rawBody := string(body)
	if !isValidSignature(r.Header.Get("X-Timestamp"), r.Header.Get("X-Signature"), rawBody) {
		http.Error(w, "invalid signature", http.StatusUnauthorized)
		return
	}
	event := parseBody(rawBody)
	eventKey := event["track_id"] + ":" + event["result"] + ":" + event["isTerminalStatus"]
	if _, loaded := seen.LoadOrStore(eventKey, rawBody); !loaded {
		// enqueue(eventKey): process outside the request
	}
	w.WriteHeader(http.StatusOK) // receipt acknowledged, not "order updated"
	w.Write([]byte("OK"))
}

func main() {
	port := os.Getenv("PORT")
	if port == "" {
		port = "3000"
	}
	http.HandleFunc("/webhooks/upayments", webhook)
	http.ListenAndServe(":"+port, nil)
}
```
```ruby Ruby (Sinatra)
# gem install sinatra rackup puma
require 'sinatra'
require 'openssl'
require 'base64'
require 'set'

SECRET = ENV.fetch('UPAYMENTS_SECRET_KEY')                 # Secret Key (HMAC)
NOTIFICATION_URL = ENV.fetch('UPAYMENTS_NOTIFICATION_URL')  # exactly the notificationUrl you sent
SEEN = Set.new                                              # replace with a database

def valid_signature?(timestamp, signature, raw_body)
  return false if timestamp.to_s.empty? || signature.to_s.empty?
  return false unless timestamp.to_s.match?(/\A\d+\z/) && (Time.now.to_i - timestamp.to_i).abs <= 60 # valid for 1 minute
  payload = "#{timestamp}POST#{NOTIFICATION_URL}#{raw_body}"
  expected = Base64.strict_encode64(OpenSSL::HMAC.digest('SHA256', SECRET, payload))
  OpenSSL.secure_compare(expected, signature)
end

post '/webhooks/upayments' do
  raw_body = request.body.read                 # raw body, read before using params
  unless valid_signature?(request.env['HTTP_X_TIMESTAMP'], request.env['HTTP_X_SIGNATURE'], raw_body)
    halt 401, 'invalid signature'
  end
  # Values are NOT URL-encoded: split on '&', then on the first '=' only. Don't URL-decode.
  event = raw_body.split('&').filter_map { |pair| pair.split('=', 2) if pair.include?('=') }.to_h
  event_key = "#{event['track_id']}:#{event['result']}:#{event['isTerminalStatus']}"
  if SEEN.add?(event_key)                      # unique index on event_key in a real database
    # enqueue(event_key): process outside the request
  end
  status 200                                   # receipt acknowledged, not "order updated"
  'OK'
end
```

### Processing the event (worker)

The worker applies a stored event to your order. This sketch shows the rules; adapt it to your database.

```javascript Worker (Node.js)
async function processEvent(event) {
  const order = await db.orders.findByOrderId(event.requested_order_id);
  if (!order) return;                                  // unknown order: log and stop

  // Terminal guard: never move a finished order back.
  if (order.paymentFinal) return;

  if (event.isTerminalStatus !== '1') {
    await db.orders.recordStatus(order.id, event.result); // informational only
    return;
  }

  // Optional: confirm with UPayments before changing the order.
  const status = await upayments.getPaymentStatus(event.track_id); // GET /get-payment-status/{track_id}
  const result = status.data.transaction.result;

  // Conditional update: only one worker can make this change.
  const changed = await db.orders.markFinalIfNotFinal(order.id, result);
  if (changed && result === 'CAPTURED') {
    await fulfilOrder(order.id);                       // runs once
  }
}
```

## Terminal status (`isTerminalStatus`)

`isTerminalStatus` tells you that the transaction will not change any more, so you can stop polling and safely update the order.

| Situation | `isTerminalStatus` |
| :--- | :--- |
| `result` is `CAPTURED` (or `PARTIAL_CAPTURE`) | `1` / `true` |
| The payment was fully refunded (`REFUND`). After a partial refund the result stays `CAPTURED` | `1` / `true` |
| The payment link expired (sent with `result` = `NOT CAPTURED`) | `1` / `true` |
| **Whitelabel KNET**, any result | `1` / `true`. A KNET payment link can be opened only once, so every KNET result is final. |
| Any other result | `0` / `false`. The customer may still complete the payment. |

When you receive a terminal `NOT CAPTURED` (for example after the link expires), you can release inventory or cancel the order right away instead of polling. The webhook status always matches what Get Payment Status returns, unless the status has changed since the webhook was sent.

## After payment: redirects

* Successful payments redirect the customer to `returnUrl`.
* All other results (failed, canceled, and so on) redirect to `cancelUrl`.

Redirects are for the customer's screen only. Update your backend from the verified webhook or Get Payment Status, never from the redirect. See [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle).

# Webhook examples

![Captured webhook request showing the form values UPayments sends](https://files.readme.io/746fb0835c6c69587b4f65baa60480adac10d9b188e46f283f71fb15a574319d-image.png)

![Captured webhook request showing the form values and the raw body](https://files.readme.io/df005557bf9ba88434def5ef04134d7cfd994e224aed9c0e52ee9cde02e6aca3-Screenshot_2026-12-02_120501.png)

![Captured webhook request for a canceled payment showing the form values and the raw body](https://files.readme.io/9a092147b59716ba7b80fb2cd70ae2627a4b9c7651d3dbbdb8e3e0aa8396e546-Screenshot_2026-12-02_120526.png)
