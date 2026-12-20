---
title: HMAC Authentication
excerpt: >-
  HMAC (Hash-based Message Authentication Code) provides an additional layer of
  security by ensuring that API requests are authentic and have not been
  modified during transit. Merchants are required to include a valid digital
  signature with every authenticated request to verify the integrity of the data
deprecated: false
hidden: false
metadata:
  robots: index
---
# How It Works

1. **Build a payload** by concatenating the timestamp, HTTP method, API path, and the raw request body.

2. **Generate an HMAC SHA-256 hash** using your unique Secret Key (HMAC).

3. **Base64-encode** the resulting hash to create the signature.

4. **Send the signature and timestamp** in the request headers along with your standard Bearer token .

5. **Validation:** The UPayments API validates the signature against the payload before processing the transaction.

## Rollout and enforcement

* **Enabled automatically:** HMAC validation is enabled for every merchant account. You don't need to ask UPayments to activate it. You only need your Secret Key (HMAC) from [Payment Gateway Details](https://my.upayments.com/api-service/plans) → **Merchant API Detail**.

* **Sandbox:** HMAC is fully supported and validated in the sandbox. Use the sandbox Secret Key (HMAC) from [Test Mode](https://developers.upayments.com/reference/test-environment-details) to test your signing.

* **Enforcement deadline:** December 31, 2026 (Kuwait Time, KWT). Until then, the sandbox and production environments accept both HMAC-signed requests and Bearer-token-only requests. From the deadline, every authenticated request must include valid HMAC headers.

* **Invalid signatures are always rejected:** If a request includes `X-Timestamp` and `X-Signature` and the signature is invalid, it is rejected immediately with `401` `INVALID_SIGNATURE`, even before the deadline. Check your signing code against the [test vectors](#test-vectors) before you send signed requests to production.

## Prerequisites

To implement HMAC, you must have the following credentials from your UPayments Dashboard:

* Merchant ID

* API Key

* Secret Key (HMAC)

<Callout icon="🚧" theme="warn">
  ## Security Warning

  Keep your Secret Key (HMAC) strictly confidential. Never expose it in client-side applications (mobile or web frontend)
</Callout>

## Required Headers

From the enforcement deadline, all requests must include the standard authorization header plus the specific HMAC security headers. See [Rollout and enforcement](#rollout-and-enforcement).

| Header        | Value                                                 |
| :------------ | :---------------------------------------------------- |
| Authorization | Bearer API_Key                                        |
| X-Timestamp   | Unix timestamp in UTC seconds                         |
| X-Signature   | The generated HMAC SHA-256 signature (Base64 encoded) |
| Content-Type  | application/json                                      |
| Accept        | application/json                                      |

## Payload Format

The payload is a concatenated string formed as follows: timestamp + HTTP_METHOD + API_PATH + REQUEST_BODY

## Example Payload

```text Payload
1718365200POSTcharge{"amount":100,"currency":"USD","order_id":"ORD123"}
```

## Signature Algorithm

The signature is generated using the following logic: signature = Base64Encode(HMAC_SHA256(payload, Secret Key (HMAC)))

## Code Implementation Examples

Each function returns the value to send in `X-Signature`. Use the same `timestamp` for `X-Timestamp`, and check your code against the [test vectors](#test-vectors).

```javascript Node.js
const crypto = require('crypto');

/**
 * Builds X-Signature for a request to the UPayments API.
 * @param {string} secretKey  Your Secret Key (HMAC)
 * @param {string} timestamp  The X-Timestamp value (Unix time in seconds)
 * @param {string} method     HTTP method, e.g. 'POST'
 * @param {string} path       Everything after /api/v1/, including path parameters and the query string
 * @param {string} body       The exact JSON string you send ('' for GET)
 */
function signRequest(secretKey, timestamp, method, path, body) {
  const payload = timestamp + method.toUpperCase() + path + body;
  return crypto.createHmac('sha256', secretKey).update(payload, 'utf8').digest('base64');
}
```
```php PHP
<?php
/**
 * Builds X-Signature for a request to the UPayments API.
 * $path is everything after /api/v1/, including path parameters and the query string.
 * $body is the exact JSON string you send ('' for GET).
 */
function signRequest(string $secretKey, string $timestamp, string $method, string $path, string $body): string {
    $payload = $timestamp . strtoupper($method) . $path . $body;
    return base64_encode(hash_hmac('sha256', $payload, $secretKey, true));
}
```
```python Python
import base64
import hashlib
import hmac


def sign_request(secret_key: str, timestamp: str, method: str, path: str, body: str) -> str:
    """Builds X-Signature for a request to the UPayments API.

    path is everything after /api/v1/, including path parameters and the query string.
    body is the exact JSON string you send ("" for GET).
    """
    payload = f"{timestamp}{method.upper()}{path}{body}"
    digest = hmac.new(secret_key.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).digest()
    return base64.b64encode(digest).decode("ascii")
```
```java Java
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.util.Base64;

public final class RequestSignature {
    /**
     * Builds X-Signature for a request to the UPayments API.
     * path is everything after /api/v1/, including path parameters and the query string;
     * body is the exact JSON string you send ("" for GET).
     */
    public static String sign(String secretKey, String timestamp, String method,
                              String path, String body) throws Exception {
        String payload = timestamp + method.toUpperCase() + path + body;
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(secretKey.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
        return Base64.getEncoder().encodeToString(mac.doFinal(payload.getBytes(StandardCharsets.UTF_8)));
    }
}
```
```go Go
package upayments

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
	"strings"
)

// SignRequest builds X-Signature for a request to the UPayments API.
// path is everything after /api/v1/, including path parameters and the query string;
// body is the exact JSON string you send ("" for GET).
func SignRequest(secretKey, timestamp, method, path, body string) string {
	mac := hmac.New(sha256.New, []byte(secretKey))
	mac.Write([]byte(timestamp + strings.ToUpper(method) + path + body))
	return base64.StdEncoding.EncodeToString(mac.Sum(nil))
}
```
```ruby Ruby
require 'openssl'
require 'base64'

# Builds X-Signature for a request to the UPayments API.
# path is everything after /api/v1/, including path parameters and the query string;
# body is the exact JSON string you send ('' for GET).
def sign_request(secret_key, timestamp, method, path, body)
  payload = "#{timestamp}#{method.upcase}#{path}#{body}"
  Base64.strict_encode64(OpenSSL::HMAC.digest('SHA256', secret_key, payload))
end
```

> 📘 Sandbox API Keys and the sandbox Secret Key (HMAC) are listed on [Test Mode](https://developers.upayments.com/reference/test-environment-details).

## Signed path examples

The API path is everything in the request URL after `/api/v1/`, including path parameters and the query string.

| Request | API path to sign |
| :------ | :--------------- |
| `POST https://sandboxapi.upayments.com/api/v1/charge` | `charge` |
| `GET https://sandboxapi.upayments.com/api/v1/get-payment-status/019ae3cc7da914644b7efd5638cdc83fv2` | `get-payment-status/019ae3cc7da914644b7efd5638cdc83fv2` |
| `GET https://sandboxapi.upayments.com/api/v1/get-payment-status?session_id=2025133235031228373483523989923251714885916179872` | `get-payment-status?session_id=2025133235031228373483523989923251714885916179872` |
| `GET https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice_id=R9kA7oMzL4` | `get-payment-status?invoice_id=R9kA7oMzL4` |

### Test vectors

Use these values to check your signing code. They use the test value `test_secret_123` as the Secret Key (HMAC) and `1766059200` as `X-Timestamp`.

| Method | API path | Request body | Expected `X-Signature` |
| :----- | :------- | :----------- | :--------------------- |
| `POST` | `charge` | `{"amount":100,"currency":"USD","order_id":"ORD123"}` | `feKuwX7ZctMvsrGEYZT4poQ3LGHZQ8dkHr2jTT7ObZM=` |
| `GET` | `get-payment-status/019ae3cc7da914644b7efd5638cdc83fv2` | (empty) | `SCpJAA4ee7wDxjB7lh6Rz04+ir+Nyhx5OpoghVqdm88=` |
| `GET` | `get-payment-status?session_id=2025133235031228373483523989923251714885916179872` | (empty) | `UVa4bxzEm2FcL2HWlBs3r5RTogjtTKRtuH1xt7jDPvM=` |

For example, the string signed for the last row is:

```text Payload for a lookup by session_id
1766059200GETget-payment-status?session_id=2025133235031228373483523989923251714885916179872
```

## Important Notes for Developers

* **Endpoint Path:** Sign everything in the URL after `/api/v1/`: the API name, any path parameters, and the query string including the `?`, exactly as they appear in the request URL. For example, sign `charge` for Charge, `get-payment-status/{track_id}` for Get Payment Status, and `get-payment-status?session_id={session_id}` for a lookup by `session_id`. See [Signed path examples](#signed-path-examples).

* **No Domain:** Do not include the domain name (e.g., `sandboxapi.upayments.com`) in the payload string.

* **Body Matching:** The request body used to generate the signature must be an exact match (including spaces and formatting) to the JSON body sent in the HTTP request.

* **GET Requests:** For GET requests (such as `Get Payment Status`), use an empty string for the request body portion of the payload

## Common Errors

* **Missing Signature Headers:** From the enforcement deadline, the request is rejected with `401` `INVALID_SIGNATURE` if X-Signature or X-Timestamp are absent. Before the deadline, the sandbox and production environments also accept Bearer-token-only requests.

* **Request Expired:** To prevent replay attacks, signatures are only valid for a **1-minute window** from the provided timestamp; an expired signature also returns `401` `INVALID_SIGNATURE`.

* **Invalid Signature:** Usually caused by a mismatch in the payload string construction or an incorrect Secret Key (HMAC). The request is rejected immediately with `401` `INVALID_SIGNATURE`, before and after the enforcement deadline.

## Security Best Practices

* **Secure Storage:** Store Secret Keys (HMAC) in environment variables or secure vault systems
  .

* **Dynamic Signatures:** Generate a fresh signature for every individual request.

* **HTTPS Only:** All API communications must be conducted over TLS/SSL (HTTPS).

<Callout icon="ℹ️" theme="info">
  ## Finding your Secret Key (HMAC)

  In the UPayments Dashboard, open **Payment Gateway Details** in the side menu ([Payment Gateway Details](https://my.upayments.com/api-service/plans)). Your Secret Key (HMAC) is shown as **Secret Key (HMAC)** in the **Merchant API Detail** section.

  </Callout>

<Callout icon="📘" theme="info">
  ### Testing from the API pages ("Try It")

  The **Try It** panel on the API pages can't create `X-Signature` for you. It sends the `X-Timestamp` and `X-Signature` values you type, and the signature expires after 1 minute. Try It also builds the JSON body itself, so a signature you calculated for a differently formatted body won't match. To send signed test requests, use Postman with the script below, or your own code with one of the [signing functions](#code-implementation-examples).
</Callout>

## Testing with Postman

You can call the API from Postman by letting a pre-request script sign each request for you.

1. Create a Postman environment with a variable named `api_secret_key` set to your **Secret Key (HMAC)**.
2. On your request (or collection), set **Authorization** to **Bearer Token** with your API Key.
3. In **Headers**, add `Content-Type: application/json` and `Accept: application/json`.
4. In **Headers**, also add `X-Signature` and `X-Timestamp` **with empty values**.
5. Paste the script below into the **Pre-request Script** (Scripts → Pre-request) tab, then send the request.

<Callout icon="🚧" theme="warn">
  ### Add the two empty headers first

  The script fills in `X-Signature` and `X-Timestamp`, but they must already exist on the request. Add both headers manually with empty values (step 4), otherwise the script will not work.
</Callout>

```javascript
const secretKey = pm.environment.get("api_secret_key").trim();

const timestamp = Math.floor(Date.now() / 1000).toString();

const method = pm.request.method.toUpperCase();

// FULL PATH, including path parameters and the query string
const rawUrl = pm.variables.replaceIn(pm.request.url.toString());

const url = new URL(rawUrl);

const apiName = (url.pathname + url.search).replace(/^\/api\/v1\//, '');

var body = '';

if (pm.request.body && pm.request.body.mode === 'raw') {
    // Resolve {{variables}} so the signed body matches the body Postman sends
    body = pm.variables.replaceIn(pm.request.body.raw || '');
}

// EXACT payload
const payload = timestamp + method + apiName + body;

const signature = CryptoJS.enc.Base64.stringify(
    CryptoJS.HmacSHA256(
        payload,
        CryptoJS.enc.Utf8.parse(secretKey)
    )
);

pm.request.headers.upsert({
    key: 'X-Timestamp',
    value: timestamp
});

pm.request.headers.upsert({
    key: 'X-Signature',
    value: signature
});
```

The signature is valid for 1 minute, so the script creates a new timestamp and signature every time you send the request.
