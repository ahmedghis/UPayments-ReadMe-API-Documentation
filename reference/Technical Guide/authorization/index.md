---
title: Authorization
excerpt: >-
  This document provides technical specifications for Authorization workflow
  APIs: /authorize, /authorize/{order_id}/capture (for capture), and
  /authorize/{order_id}/void. These APIs support a two-step payment process,
  allowing merchants to reserve funds first (Authorization) and then confirm the
  final amount (Capture) or release the reserved funds (Void).
deprecated: false
hidden: false
metadata:
  robots: index
next:
  description: >-
    Below are 3 main APIs needed to complete Authorize, Capture and Void
    workflow:
  pages:
    - slug: authorize
      title: Authorize
      type: endpoint
    - slug: capture
      title: Capture
      type: endpoint
    - slug: void
      title: Void
      type: endpoint
---
## Shared Request Data Models

The following objects are used across one or more API requests.

### Product Model

| Input Parameter | Type    | Max Length | Description                               |
| :-------------- | :------ | :--------- | :---------------------------------------- |
| name            | String  | 255        | Name of the product or service.           |
| description     | String  | 255        | Detailed description of the product/item. |
| price           | Decimal | 6          | Unit price of the product.                |
| quantity        | Integer | 18         | Number of units purchased.                |

<br />

### Order Model

| Input Parameter | Type    | Max Length | Description                                                                                          |
| :-------------- | :------ | :--------- | :--------------------------------------------------------------------------------------------------- |
| id              | String  | 50         | Merchant's unique ID for the order (used to track the overall payment lifecycle).                    |
| reference       | String  | 255        | Secondary internal reference number for the order.                                                   |
| description     | String  | 255        | A brief description of the transaction's purpose.                                                    |
| currency        | String  | 3          | The 3-letter currency code (e.g., "KWD").                                                            |
| amount          | Decimal | \-         | The total amount for the current transaction (authorization amount, capture amount, or void amount). The minimum is 0.001 KWD (other currencies: after conversion to KWD). KWD amounts accept up to 3 decimal places. |

<br />

### Payment Gateway Model

| Input Parameter | Type   | Max Length | Description                                                                      |
| :-------------- | :----- | :--------- | :------------------------------------------------------------------------------- |
| src             | String | 14         | Specifies the payment source (knet, apple-pay, samsung-pay, google-pay, and cc). Required with a whitelabel API key; leave `paymentGateway` out with a non-whitelabel key to show the UPayments hosted page. |

<br />

### Customer Model

| Input Parameter | Type   | Max Length | Description                                           |
| :-------------- | :----- | :--------- | :---------------------------------------------------- |
| uniqueId        | String | 50         | Unique identifier for the customer.                   |
| name            | String | 100        | Customer's full name.                                 |
| email           | String | 100        | Customer's email address.                             |
| mobile          | String | 15         | Customer's mobile number, including the country code. |

<br />

## Enhancements and Updates

We have expanded our Authorization capabilities to support complex merchant workflows, multi-merchant platforms, and modern digital wallets.<br />**Key Enhancements**

1. **Partial Capture Logic**
   Settle a final amount that is less than or equal to the original pre-authorized total
   Use Cases: When final order fulfillment costs less than estimated (e.g., out-of-stock items, weighted items, or adjusted service charges).
   How it Works: Pass the updated final amount in your POST request to /authorize/{order_id}/capture
   The remaining uncaptured balance is released back to the cardholder
2. **Multi-Merchant Support in Capture API**<br />Process multi-merchant payouts directly during the capture step for marketplace and platform businesses.<br />Use Cases: E-commerce marketplaces, delivery platforms, and booking portals where funds need to be split across sub-merchants.<br />How it Works: Include the extraMerchantData array in your POST request to /authorize/{order_id}/capture to specify IBANs, sub-merchant settlement amounts, and platform commission rates.
3. **Expanded Digital Wallet Support**<br />You can now authorize holds using KNET and digital wallets in addition to credit cards by setting the payment source in paymentGateway.src<br />Supported Sources: knet, apple-pay, samsung-pay, google-pay, and cc.
4. **Automated Authorization Expiration & Cleanup**<br />Automatically track and expire authorizations that have passed their valid time window.<br />The backend computes an explicit expiration timestamp (expires_at) at transaction creation time based on **AuthorizationExpiryInMinutes&#x20;**(or default fallback values).<br />A scheduled system job runs to sweep and automatically expire any active Authorization transactions that have expired.

## How Authorization Works

### Before you start

* **Activation:** Authorization must be enabled for your merchant account from the UPayments admin portal by your UPayments Account Manager. If it is not enabled, the API returns a validation error asking you to contact customer support.
* **Checkout type:** Authorization works with both API key types. With a **whitelabel** key you host the checkout and must send `paymentGateway.src`. With a **non-whitelabel** key the customer is sent to the UPayments hosted checkout page.
* **Order ID:** The `{order_id}` in the Capture and Void paths is the `order.id` you sent in `POST /authorize`. `order.id` is required in the Authorize, Capture and Void requests.

### What happens to the customer's money

| Action | Credit/debit cards and digital wallets | KNET |
| :--- | :--- | :--- |
| Authorize | The amount is held on the card. | The customer is charged the full amount. |
| Full capture | The held amount is collected. | Nothing further happens; no amount is refunded. |
| Partial capture | The captured amount is collected and the remaining balance is released automatically (a partial void). | The captured amount is kept and the difference is refunded to the customer. |
| Void | The full held amount is released. | The full amount is refunded to the customer. |
| Expiry (no capture or void in time) | The held amount is released. | The amount is refunded automatically. |

### Void rules

* Void supports **full void only**: it releases the whole authorized amount.
* To release part of a hold, capture the lower amount. The remaining balance is voided automatically.
* After a partial capture, a void request is refused with `Transaction is partially captured. We can not proceed for VOID`.

### Combining Authorization with other features

* **Saved cards:** Supported. Send `tokens.customerUniqueToken` in `POST /authorize` to offer saved cards and card saving.
* **Multi-merchant split:** Supported at capture. Send the `extraMerchantData` array in `POST /authorize/{order_id}/capture`, the same as in the [Multi-merchant API](https://developers.upayments.com/reference/multi-merchant-api).
* **Invoices:** Not supported. `paymentGateway.src` cannot be `create-invoice` in `POST /authorize`.
