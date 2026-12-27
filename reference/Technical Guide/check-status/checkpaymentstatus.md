---
excerpt: ''
api:
  file: upayments-api.json
  operationId: checkpaymentstatus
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

This API is designed to retrieve the status and details of a previously initiated transaction. Its primary function is to allow the client to update their internal transaction records with the most current information.

## Rate Limiting Policy

To ensure system stability and fair usage, clients are restricted to a maximum of 800 requests per minute to this endpoint, the same as all UPayments APIs. If this rate limit is exceeded, the client's access will be temporarily blocked from making further requests. Retry a rate-limited request with exponential backoff (for example after 1, 2, 4 and 8 seconds), and poll no more often than you need to.

## Usage - Three Ways to Check Status

The `get-payment-status` API can be utilized in three different ways, depending on the unique identifier you have available:

- **By&#x20;**`track_id`**&#x20;(URL Path Parameter)**
  The `track_id `is a unique identifier generated for every transaction attempt.
  - **How to get the&#x20;**`track_id`**:** It can be fetched from the redirect URLs (returnUrl, cancelUrl) or received via the <Anchor target="_blank" href="https://developers.upayments.com/reference/webhook">Notification Webhook</Anchor>.
  - **API Endpoint Format:** The merchant should pass the `track_id `directly as a URL Path Parameter.

| Method | Endpoint Format                                                                                                                                 | Example                                                                                                                                                                                        |
| :----- | :---------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET    | [https://sandboxapi.upayments.com/api/v1/get-payment-status/{track\_id}](https://sandboxapi.upayments.com/api/v1/get-payment-status/{track_id}) | [https://sandboxapi.upayments.com/api/v1/get-payment-status/019ae3cc7da914644b7efd5638cdc83fv2](https://sandboxapi.upayments.com/api/v1/get-payment-status/019ae3cc7da914644b7efd5638cdc83fv2) |

<br />

- **By&#x20;**`session_id`**&#x20;(Query Parameter)**
  The `session_id `is a system-generated identifier for the transaction session.
  - **How to get the&#x20;**`session_id`**:** It is the `session_id` query parameter of the payment link (`data.link`) in the charge response. A link that opens the KNET page directly has no `session_id`.
  - **API Endpoint Format:** The merchant should pass the `session_id` as a Query Parameter. Try it on [Get Payment Status by Session or Invoice ID](https://developers.upayments.com/reference/checkpaymentstatusbyquery).

| Method | Endpoint Format                                                                                                                                                            | Example                                                                                                                                                                                                                                             |
| :----- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET    | [https://sandboxapi.upayments.com/api/v1/get-payment-status?session\_id={session\_id}](https://sandboxapi.upayments.com/api/v1/get-payment-status?session_id={session_id}) | [https://sandboxapi.upayments.com/api/v1/get-payment-status?session\_id=2025133235031228373483523989923251714885916179872](https://sandboxapi.upayments.com/api/v1/get-payment-status?session_id=2025133235031228373483523989923251714885916179872) |

<br />

  **Before the customer pays:** You can query by `session_id` straight after creating the payment link, even before the customer opens it. The API returns `201` with `result: "NOT CAPTURED"`, `status: "PENDING"` and `error_message: "Not Processed"`, and `track_id` stays `null` until the customer selects a payment method. Treat this as pending, not failed.

```json Response before the customer pays (by session_id)
{
    "status": true,
    "message": "Response received successfully",
    "data": {
        "transaction": {
            "order_id": "202210101255255144669",
            "refund_order_id": null,
            "payment_id": null,
            "invoice_id": null,
            "result": "NOT CAPTURED",
            "error_message": "Not Processed",
            "payment_type": null,
            "payment_method": null,
            "track_id": null,
            "tran_id": null,
            "auth": null,
            "ref": null,
            "post_date": null,
            "transaction_date": null,
            "payment_date": null,
            "is_save_card": false,
            "from_plugin": false,
            "product_details": null,
            "reference": "202210101202210101",
            "total_paid_non_kwd": "20.000",
            "total_price": "20.000",
            "currency_type": "KWD",
            "status": "PENDING",
            "session_id": "20260106001812470055613795903918492112333204655473",
            "error_url": "https://error.com",
            "success_url": "https://upayments.com/en/",
            "redirect_url": "https://error.com",
            "notify_url": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216",
            "notify_url_called": null,
            "notify_url_response": null,
            "whitelabled": null,
            "customer_id": null,
            "customer_unique_id": "2129879kjbljg767881",
            "merchant_requested_order_id": "202210101255255144669",
            "extra_merchants_data": null,
            "is_paid_from_knet": null,
            "is_paid_from_cc": null,
            "is_from_nbk": null,
            "customer_extra_data": "User define data",
            "created_at": "2026-12-17T22:06:00.000000Z",
            "customer": {
                "name": "John Smith",
                "email": "john.smith@example.com",
                "mobile_number": "+96512345678"
            }
        }
    }
}
```


- **By&#x20;**`invoice_id`**&#x20;(Query Parameter)**
  This method is specifically used for transactions initiated via the `create-invoice` `Charge `API
  - **How to get the&#x20;**`encrypted_invoice_id`**:** The `encrypted_invoice_id `is returned in the response of the `create-invoice` API.
  - **API Endpoint Format:** The merchant should pass the `encrypted_invoice_id` as a Query Parameter. Try it on [Get Payment Status by Session or Invoice ID](https://developers.upayments.com/reference/checkpaymentstatusbyquery).

| Method | Endpoint Format                                                                                                                                                                               | Example                                                                                                                                                               |
| :----- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET    | [https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice\_id=encrypted\_invoice\_id](https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice_id={encrypted_invoice_id}) | [https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice\_id=R9kA7oMzL4](https://sandboxapi.upayments.com/api/v1/get-payment-status?invoice_id=R9kA7oMzL4) |

<br />