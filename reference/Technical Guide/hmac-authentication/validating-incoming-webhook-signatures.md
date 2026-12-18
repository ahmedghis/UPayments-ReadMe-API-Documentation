---
title: Validating Incoming Webhook Signatures
excerpt: >-
  When UPayments sends real-time transaction updates to your `notificationUrl`
  (webhook), an HMAC signature is included in the request headers. Validating
  this signature on your server ensures that the webhook originated from
  UPayments and that the payload was not tampered with during transit.
deprecated: false
hidden: false
metadata:
  robots: index
---
#### **How Webhook Validation Works**

To verify an incoming webhook, follow the exact same steps used for generating outbound request signatures:

1. **Extract Headers & Body:** Retrieve the `X-Timestamp` (timestamp in UTC seconds) and `X-Signature` headers, along with the raw, unparsed request body sent by UPayments (a `key=value&...` string whose values are not URL-encoded; not JSON).
2. **Reconstruct the Payload String:** Build the string-to-sign using the timestamp, HTTP method (`POST`), webhook URL, and raw request body.
3. **Generate the Expected Signature:** Calculate the HMAC SHA-256 hash using your **Secret Key (HMAC)** and Base64-encode the result.
4. **Check the timestamp:** A webhook signature is valid for **1 minute**. Reject the webhook if `X-Timestamp` is more than 60 seconds away from your server's time (keep your clock synchronized with NTP).
5. **Compare Signatures:** Compare your generated signature against the `X-Signature` header value received in the request. If they match, the request is authentic.

***

<Callout icon="⚠️" theme="warn">
  ### **Key Difference: Full URL vs. Relative Path**

  > When generating signatures for **outbound API requests**, the payload uses only the relative endpoint path following `/api/v1/` (e.g., `charge`).
  >
  > However, for **incoming Webhook signature validation**, the payload string must contain the **full notification URL** starting with `https://` or `http://`.
</Callout>

#### **Webhook Payload Format**

```
timestamp + HTTP_METHOD + FULL_NOTIFICATION_URL + RAW_REQUEST_BODY
```

* `timestamp`: The value from the `X-Timestamp` header.
* `HTTP_METHOD`: Always `POST` for webhooks.
* `FULL_NOTIFICATION_URL`: The complete, absolute webhook URL configured in your request (e.g., `https://yourdomain.com/api/v1/webhook`).
* `RAW_REQUEST_BODY`: The exact raw body received in the HTTP request. Values are not URL-encoded. Do not parse and re-encode it.

***

#### **Webhook Verification Examples**

Each function takes the raw body and the exact `notificationUrl` you sent, and uses a constant-time comparison. All six were tested against the test vector below. They check the signature only; also apply the 1-minute timestamp check from step 4, as the complete handlers do (the test vector uses a fixed past timestamp, so leave the age check out when testing with it). For complete endpoints (raw body, storing the event, responses), see [Webhook](https://developers.upayments.com/reference/webhook#handler-examples).

> 🚧 Use the exact `notificationUrl` you sent, stored in configuration. Don't rebuild it from the incoming request: behind a proxy or load balancer the scheme, host or port your server sees can differ.

```javascript Node.js
const crypto = require('crypto');

/**
 * Verifies a UPayments webhook signature.
 * @param {string} secretKey        Your Secret Key (HMAC)
 * @param {string} notificationUrl  The exact notificationUrl you sent
 * @param {string} timestamp        X-Timestamp header
 * @param {string} signature        X-Signature header
 * @param {string} rawBody          Raw request body, unparsed
 */
function verifyWebhookSignature(secretKey, notificationUrl, timestamp, signature, rawBody) {
  if (!timestamp || !signature) return false;
  const payload = timestamp + 'POST' + notificationUrl + rawBody;
  const expected = crypto.createHmac('sha256', secretKey).update(payload, 'utf8').digest('base64');
  const a = Buffer.from(expected);
  const b = Buffer.from(signature);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}
```
```php PHP
<?php
/**
 * Verifies a UPayments webhook signature.
 * $notificationUrl is the exact notificationUrl you sent; $rawBody is file_get_contents('php://input').
 */
function verifyWebhookSignature(string $secretKey, string $notificationUrl, string $timestamp, string $signature, string $rawBody): bool {
    if ($timestamp === '' || $signature === '') return false;
    $payload  = $timestamp . 'POST' . $notificationUrl . $rawBody;
    $expected = base64_encode(hash_hmac('sha256', $payload, $secretKey, true));
    return hash_equals($expected, $signature);
}
```
```python Python
import base64
import hashlib
import hmac


def verify_webhook_signature(secret_key: str, notification_url: str,
                             timestamp: str, signature: str, raw_body: str) -> bool:
    """Verifies a UPayments webhook signature.

    notification_url is the exact notificationUrl you sent; raw_body is the unparsed request body.
    """
    if not timestamp or not signature:
        return False
    payload = f"{timestamp}POST{notification_url}{raw_body}"
    digest = hmac.new(secret_key.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).digest()
    expected = base64.b64encode(digest).decode("ascii")
    return hmac.compare_digest(expected, signature)
```
```java Java
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Base64;

public final class WebhookSignature {
    /** Verifies a UPayments webhook signature. notificationUrl is the exact notificationUrl you sent. */
    public static boolean verify(String secretKey, String notificationUrl,
                                 String timestamp, String signature, String rawBody) throws Exception {
        if (timestamp == null || timestamp.isEmpty() || signature == null || signature.isEmpty()) return false;
        String payload = timestamp + "POST" + notificationUrl + rawBody;
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(secretKey.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
        String expected = Base64.getEncoder().encodeToString(mac.doFinal(payload.getBytes(StandardCharsets.UTF_8)));
        return MessageDigest.isEqual(expected.getBytes(StandardCharsets.UTF_8), signature.getBytes(StandardCharsets.UTF_8));
    }
}
```
```go Go
package webhook

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
)

// VerifyWebhookSignature verifies a UPayments webhook signature.
// notificationURL is the exact notificationUrl you sent; rawBody is the unparsed request body.
func VerifyWebhookSignature(secretKey, notificationURL, timestamp, signature, rawBody string) bool {
	if timestamp == "" || signature == "" {
		return false
	}
	mac := hmac.New(sha256.New, []byte(secretKey))
	mac.Write([]byte(timestamp + "POST" + notificationURL + rawBody))
	expected := base64.StdEncoding.EncodeToString(mac.Sum(nil))
	return hmac.Equal([]byte(expected), []byte(signature))
}
```
```ruby Ruby
require 'openssl'
require 'base64'

# Verifies a UPayments webhook signature.
# notification_url is the exact notificationUrl you sent; raw_body is the unparsed request body.
def verify_webhook_signature(secret_key, notification_url, timestamp, signature, raw_body)
  return false if timestamp.to_s.empty? || signature.to_s.empty?
  payload = "#{timestamp}POST#{notification_url}#{raw_body}"
  expected = Base64.strict_encode64(OpenSSL::HMAC.digest('SHA256', secret_key, payload))
  OpenSSL.secure_compare(expected, signature)
end
```

#### **Test vector**

Use these values to check your implementation. Your function must return `true` for this input, and `false` if you change any character of the body.

| Input | Value |
| :---- | :---- |
| Secret Key (HMAC) | `test_secret_123` (test value only) |
| `notificationUrl` | `https://merchant.example.com/webhooks/upayments` |
| `X-Timestamp` | `1766059200` |
| Raw body | The example body on the [Webhook](https://developers.upayments.com/reference/webhook#delivery-format) page |
| Expected `X-Signature` | `QQ2qCItJ7PDqpJQU7SiFuzqdnlwf9GO1ZO3MI79lDt4=` |
