---
excerpt: Get the status of a payment by its session_id, or by its encrypted invoice ID for payments created with create-invoice.
api:
  file: upayments-api.json
  operationId: checkpaymentstatusbyquery
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

## Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

Use this endpoint when you don't have the `track_id` yet. Pass **one** of the two query parameters. When you sign the request, the signed path includes the query string, for example `get-payment-status?session_id={session_id}` (see [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication#signed-path-examples)). To look a payment up by `track_id`, use [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus).

| Query parameter | Where it comes from | Example |
| :-------------- | :------------------ | :------ |
| `session_id` | The `session_id` query parameter of the payment link (`data.link`) in the charge response | `https://sandboxapi.upayments.com/api/v1/get-payment-status?session_id=2025133235031228373483523989923251714885916179872` |
| `invoice_id` | The `encrypted_invoice_id` in the response of the `create-invoice` Charge API. Use it only for payments created that way. | `https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice_id=R9kA7oMzL4` |

## Before the customer pays

You can query by `session_id` straight after creating the payment link, even before the customer opens it. The API returns `201` with `result: "NOT CAPTURED"`, `status: "PENDING"` and `error_message: "Not Processed"`, and `track_id` stays `null` until the customer selects a payment method. Treat this as pending, not failed.

If no payment matches the `session_id` or `invoice_id`, the API returns `404` with `"message": "Transaction not found"`.

The response has the same fields as [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus). See [Payment States](https://developers.upayments.com/reference/payment-states) for what each status means.
