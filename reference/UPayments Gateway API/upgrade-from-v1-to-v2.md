---
title: Upgrade from V1 to V2
excerpt: 'Move your integration from UInterface V1 (legacy) to UInterfaceV2 - new endpoints, authentication, request fields, webhooks, plugins, testing and go-live.'
deprecated: false
hidden: false
metadata:
  title: Upgrade from UPayments V1 to V2
  description: Step-by-step guide to upgrade a UPayments integration from UInterface V1 (api.upayments.com) to UInterfaceV2 - endpoint mapping, Bearer and HMAC authentication, charge field mapping, webhooks, status checks, plugins, testing and go-live.
  robots: index
next:
  description: ''
---
<Callout icon="🚧" theme="warn">
  ### V1 is switched off

  The deadline to upgrade was **December 15, 2026**, and the V1 servers are now switched off. An integration that still calls V1 can't process payments until you upgrade it to V2.

  V2 requests must also be signed with HMAC from **December 31, 2026 (Kuwait Time, KWT)**, so add signing as part of this upgrade. See [Rollout and enforcement](https://developers.upayments.com/reference/hmac-authentication#rollout-and-enforcement).
</Callout>

## Are you on V1?

You are on V1 if your code or plugin does any of these:

* calls `api.upayments.com` or `statusapi.upayments.com`, for example `https://api.upayments.com/payment-request`;
* sends `merchant_id`, `username`, `password` and `api_key` in the request body;
* sends fields such as `total_price`, `CurrencyCode`, `success_url`, `error_url` or `test_mode`.

V2 integrations call `https://uapi.upayments.com/api/v1` (production) or `https://sandboxapi.upayments.com/api/v1` (sandbox). The `/api/v1` in these URLs is part of the V2 address. It does not mean UInterface V1.

If you use a plugin for your store, go to [Upgrade a plugin](#upgrade-a-plugin). If your own code calls the API, follow the steps below.

## What changes

| | V1 | V2 |
| :- | :- | :- |
| Base URL | `https://api.upayments.com` | `https://uapi.upayments.com/api/v1` |
| Test environment | `https://api.upayments.com/test-payment` with `test_mode` | Separate [sandbox](https://developers.upayments.com/reference/test-environment-details): `https://sandboxapi.upayments.com/api/v1` |
| Authentication | Credentials in the request body | `Authorization: Bearer {API Key}` plus an HMAC signature in the headers |
| API Key | Encrypted API key in production | The same production API Key, sent as it is, **not** encrypted |
| Saved cards | Card tokens | The same card tokens work in V2 |
| Request body | Flat fields | JSON with `order`, `reference`, `customer` and `products` blocks |
| Payment link in the response | `paymentURL` | `data.link` |
| Payment result | `success_url`, `error_url`, `notifyURL` | `returnUrl`, `cancelUrl`, `notificationUrl`, with [signed webhooks](https://developers.upayments.com/reference/webhook) |

For everything V2 offers, see [New Features: UInterfaceV2](https://developers.upayments.com/reference/uinterface-features).

## Upgrade your API integration

### 1. Get your V2 credentials

You need two values:

| Credential | Used for |
| :--------- | :------- |
| **API Key** | The `Authorization: Bearer {API Key}` header |
| **Secret Key (HMAC)** | Signing your requests and verifying webhooks. Never send it in a request. |

* **Sandbox:** use the shared test keys in [Test Mode](https://developers.upayments.com/reference/test-environment-details).
* **Production:** open <Anchor target="_blank" href="https://my.upayments.com/api-service/plans">Payment Gateway Details</Anchor> → **Merchant API Detail** in the UPayments Dashboard.

Your production API Key is the same in V1 and V2, but V2 doesn't use the encrypted version of it. Send the key exactly as the Dashboard shows it. Don't use your V1 secret key either: sign with the Secret Key (HMAC). V2 doesn't use `merchant_id`, `username` or `password` in requests.

### 2. Replace the endpoints

Build and test against the sandbox first. Every V2 path below is the same in both environments; only the base URL changes:

* Sandbox: `https://sandboxapi.upayments.com/api/v1`
* Production: `https://uapi.upayments.com/api/v1`

| Action | V1 URL | V2 method and path |
| :----- | :----- | :----------------- |
| [Create a payment](https://developers.upayments.com/reference/addcharge) | `https://api.upayments.com/payment-request`<br />Test: `https://api.upayments.com/test-payment` | `POST /charge` |
| [Create a customer unique token](https://developers.upayments.com/reference/createcustomeruniquetoken) (to save cards) | `https://api.upayments.com/api/merchant/token` | `POST /create-customer-unique-token` |
| [Add a card](https://developers.upayments.com/reference/addcard) | `https://api.upayments.com/api/merchant/token` | `POST /add-card` |
| [Retrieve saved cards](https://developers.upayments.com/reference/retrievecustomercards) | `https://api.upayments.com/api/merchant/user/cards` | `POST /retrieve-customer-cards` |
| [Get payment status](https://developers.upayments.com/reference/checkpaymentstatus) | `https://statusapi.upayments.com/api/check/payment/status` | `GET /get-payment-status/{track_id}` |
| [Check payment button availability](https://developers.upayments.com/reference/paymentbuttonavailabilitystatus) (whitelabel) | `https://statusapi.upayments.com/api/check/button/status` | `GET /check-payment-button-status` |
| [Create a refund](https://developers.upayments.com/reference/refund) | `https://api.upayments.com/create-refund` | `POST /create-refund` |
| [Delete a refund](https://developers.upayments.com/reference/delete-refund) | `https://api.upayments.com/delete-refund` | `POST /delete-refund` |
| [Create a multi-merchant refund](https://developers.upayments.com/reference/multi-merchant-refund) | `https://api.upayments.com/create-multivendor-refund` | `POST /create-multivendor-refund` |
| [Delete a multi-merchant refund](https://developers.upayments.com/reference/delete-multi-merchant-refund) | Not available | `POST /delete-multivendor-refund` |

Cards saved in V1 carry over: the same card tokens work in V2, so customers don't need to save their cards again.

### 3. Authenticate and sign every request

Remove the V1 credentials from the request body and send these headers instead:

| Header | Value |
| :----- | :---- |
| `Authorization` | `Bearer {API Key}` |
| `X-Timestamp` | Current Unix time in seconds |
| `X-Signature` | `Base64(HMAC-SHA256(X-Timestamp + METHOD + path + body, Secret Key (HMAC)))` |
| `Content-Type` | `application/json` |
| `Accept` | `application/json` |

`path` is everything after `/api/v1/`, for example `charge`. `body` is the exact JSON string you send, or an empty string for `GET`. Copy a signing function for your language from [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) and check it against the [test vectors](https://developers.upayments.com/reference/hmac-authentication#test-vectors).

### 4. Convert the payment request

| V1 field | V2 field | Notes |
| :------- | :------- | :---- |
| `merchant_id`, `username`, `password`, `api_key` | None | Replaced by the headers in step 3. |
| `test_mode` | None | Use the sandbox or production base URL with the matching keys. |
| `order_id` | `order.id` | Required. Your own order ID, up to 50 characters. |
| `total_price` | `order.amount` | Required. Send a number, not a string. Must be more than 0.050 KWD. |
| `CurrencyCode` | `order.currency` | Required. For example `KWD`. |
| `Reference` | `reference.id` | Required. Your own reference, up to 35 characters. |
| `ProductTitle` | `order.description` | Required. |
| `ProductName`, `ProductPrice`, `ProductQty` | `products[].name`, `products[].price`, `products[].quantity` | One object per product instead of separate arrays. |
| `CstFName`, `CstEmail`, `CstMobile` | `customer.name`, `customer.email`, `customer.mobile` | Send the mobile number with its country code. |
| `success_url` | `returnUrl` | Required. |
| `error_url` | `cancelUrl` | Required. |
| `notifyURL` | `notificationUrl` | Required. |
| `payment_gateway` | `paymentGateway.src` | Whitelabel only, for example `knet` or `cc`. |
| `whitelabled` | None | Your API Key is either whitelabel or non-whitelabel. See [Whitelabel & Non-Whitelabel](https://developers.upayments.com/reference/whitelabel-api). |
| `ExtraMerchantsData` | `extraMerchantData` | Multi-merchant only. An array with one object per sub-merchant. See [Multi-merchant Payment](https://developers.upayments.com/reference/multi-merchant-api). |
| Not in V1 | `language` | Required. `en` or `ar`. |

A V2 request to `POST /charge`:

```json POST /charge
{
  "order": {
    "id": "ORD17976069399179623",
    "description": "Order from my shop",
    "currency": "KWD",
    "amount": 20
  },
  "language": "en",
  "reference": { "id": "ORD17976069399179623" },
  "customer": { "name": "Test Customer", "email": "test@example.com", "mobile": "+96512345678" },
  "returnUrl": "https://shop.example.com/payment/return",
  "cancelUrl": "https://shop.example.com/payment/cancel",
  "notificationUrl": "https://shop.example.com/webhooks/upayments"
}
```

```json Response (201)
{
  "status": true,
  "message": "Payment link generated successfully",
  "data": { "link": "https://..." }
}
```

Redirect the customer to `data.link` instead of `paymentURL`. All fields are listed in [Make Charge](https://developers.upayments.com/reference/addcharge).

### 5. Update how you confirm payments

* **Redirects:** don't mark an order as paid because the customer reached `returnUrl`. Use the `track_id` in the query string to check the payment on your server.
* **Webhooks:** the V2 body is `key=value` pairs, not JSON. Verify `X-Signature`, then return `200` within 25 seconds. UPayments doesn't resend a failed webhook. See [Webhook](https://developers.upayments.com/reference/webhook).
* **Status checks:** call `GET /get-payment-status/{track_id}`. An order is paid only when `result` is `CAPTURED`, `isTerminalStatus` is `true`, and the amount and currency match your order.

### 6. Test in the sandbox

Use the sandbox keys and [test cards](https://developers.upayments.com/reference/test-cards), and run the scenarios in [Testing Your Integration](https://developers.upayments.com/reference/testing-your-integration). Test every feature you used in V1, including saved cards, refunds and multi-merchant payments.

### 7. Switch to production

- [ ] The base URL is `https://uapi.upayments.com/api/v1`.
- [ ] The API Key and Secret Key (HMAC) are your production keys, not the sandbox keys, the encrypted V1 API key or the V1 secret key.
- [ ] Every request is signed.
- [ ] The features you use (whitelabel, saved cards, multi-merchant, multi-currency) are enabled on your account.
- [ ] No calls to `api.upayments.com` or `statusapi.upayments.com` are left in your code or scheduled jobs.
- [ ] You made a small real payment and checked the webhook, the payment status and your order.

Then work through the full [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist).

## Upgrade a plugin

If your store uses a UPayments V1 plugin, install the latest V2 version from its page. Only the latest versions support HMAC signing.

* [WooCommerce](https://developers.upayments.com/reference/woocommerce)
* [Shopify](https://developers.upayments.com/reference/shopify)
* [Magento](https://developers.upayments.com/reference/magento)
* [OpenCart](https://developers.upayments.com/reference/opencart)
* [CS-Cart](https://developers.upayments.com/reference/cs-cart)
* [Odoo](https://developers.upayments.com/reference/odoo)

After you install it, enter your production API Key in the plugin settings. You don't need to write any signing code. WooCommerce also has a **Secret Key (HMAC)** field, which is optional: if you leave it empty, UPayments handles HMAC signing for you. Then make a small real payment to check that orders update correctly.

## Common upgrade errors

| What you see | Usual cause | Solution |
| :----------- | :---------- | :------- |
| Requests to `api.upayments.com` or `statusapi.upayments.com` fail | The V1 servers are switched off | Move to the V2 endpoints in [step 2](#2-replace-the-endpoints). |
| `Not a valid API request` | Often the V1 encrypted API key in the `Authorization` header | Use the normal API Key from the Dashboard. |
| `401` `INVALID_SIGNATURE` | Signed with the V1 secret key or the API Key, or the body changed after signing | Sign the exact body you send with the V2 Secret Key (HMAC). |
| `422` with field messages in `errors` | V1 field names, or a missing required field | Check the field names in [step 4](#4-convert-the-payment-request). |

More problems and solutions: [Troubleshooting](https://developers.upayments.com/reference/troubleshooting).

## Need help?

Contact [api.support@upayments.com](mailto:api.support@upayments.com). Include your merchant ID, the endpoint you call and the error message. Never send your Secret Key (HMAC).
