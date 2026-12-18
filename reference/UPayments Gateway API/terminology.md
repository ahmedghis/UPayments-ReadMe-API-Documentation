---
title: Terminology
excerpt: The meaning of each payment term, ID and credential used in the UPayments API documentation.
deprecated: false
hidden: false
metadata:
  title: UPayments API Terminology
  description: Definitions of payment initiation, authorization, capture, completion, settlement, cancellation, void, refund and expiration, plus the IDs and credentials used by the UPayments API.
  robots: index
next:
  description: ''
---
This page defines the terms used across the UPayments documentation. Each term has one meaning, and the documentation uses it only in that meaning.

## Payment lifecycle

| Term | Meaning | API, field or status |
| :--- | :------ | :------------------- |
| **Payment initiation** | You create a payment request. UPayments returns a payment link; no money moves yet. | [Make Charge](https://developers.upayments.com/reference/addcharge) (`POST /charge`) returns `data.link`. |
| **Payment authorization** | Funds are held (reserved) on the customer's card but not charged. Only the Authorization flow does this. | [Authorize](https://developers.upayments.com/reference/authorize) (`POST /authorize`); result `AUTHORIZED` or `APPROVED`. |
| **Payment capture** | Funds are taken from the customer. For a normal charge this happens when the customer pays. For an authorization it happens when you call Capture. | Result `CAPTURED`. [Capture](https://developers.upayments.com/reference/capture) (`POST /authorize/{order_id}/capture`). |
| **Payment completion** | The payment has reached a final result that will not change. A successful completion is a `CAPTURED` result. | `isTerminalStatus` = `1` (webhook) or `true` ([Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus)). |
| **Payment settlement** | Captured funds are deposited into your (or a sub-merchant's) bank account. | [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus): `deposited`, `deposited_date`. |
| **Payment cancellation** | The customer cancels on the payment page. The customer is sent to `cancelUrl`. | Result `CANCELED` (KNET). |
| **Void** | You release a held authorization without charging it. Void always releases the full held amount. | [Void](https://developers.upayments.com/reference/void) (`POST /authorize/{order_id}/void`); result `VOIDED`. |
| **Payment refund** | Money from a captured payment is returned to the customer, fully or partly. The total of all refunds can't be more than the original payment. | [Create Refund](https://developers.upayments.com/reference/refund) (`POST /create-refund`); result `REFUND`. |
| **Refund cancellation** | You cancel a refund before it is processed. | [Delete Refund](https://developers.upayments.com/reference/delete-refund), [Delete Multi-merchant Refund](https://developers.upayments.com/reference/delete-multi-merchant-refund). |
| **Payment expiration** | The payment link was not paid in time. The payment ends as `NOT CAPTURED` with `isTerminalStatus` true. | `paymentLinkExpiryInMinutes` (default 30 minutes; whitelabel KNET is always 7 minutes). |
| **Authorization expiration** | A held authorization was neither captured nor voided in time, so the full amount is released automatically. | `AuthorizationExpiryInMinutes` (default 24 hours for KNET, 7 days for cards). |
| **Auto deduction** | A saved card is charged without the customer present. | [Create Auto Deduct Request](https://developers.upayments.com/reference/autodeduct) (`POST /auto-deduct`). |

Payment **result** values (`CAPTURED`, `NOT CAPTURED`, `FAILED`, and so on) are defined in [Possible Gateway Responses](https://developers.upayments.com/reference/possible-gateway-responses).

## Notifications and redirects

| Term | Meaning |
| :--- | :------ |
| **Webhook** | A server-to-server `POST` that UPayments sends to your `notificationUrl` (payments) or `notifyUrl` (refunds). It is signed with `X-Signature`. |
| **Redirect** | The customer's browser is sent to `returnUrl` (successful payment) or `cancelUrl` (any other result). A redirect is not proof of payment. |
| **Terminal status** | A result that will not change any more: `isTerminalStatus` is `1` / `true`. Only captured, refunded and expired payments are terminal, plus every KNET result of a whitelabel KNET payment. |

## IDs

| ID | Who creates it | Use it for |
| :- | :------------- | :--------- |
| `order.id` | You | Your order or transaction ID, sent in the request. Returned as `requested_order_id`. |
| `reference.id` | You | Your reference for the request. Returned as `reference` by Get Payment Status. Used by [Bulk Refund by Reference](https://developers.upayments.com/reference/bulk-refund-by-reference-api). |
| `track_id` (`trackId` in some JSON responses) | UPayments | Looking up a payment with Get Payment Status and Get Deposit Status. |
| `order_id` | UPayments | The UPayments order ID for the payment. |
| `refund_order_id` | UPayments | Returned with the payment. In the documented examples it equals `order_id`. |
| `invoice_id` | UPayments | The UPayments invoice ID. |
| Customer unique token | You | An integer of 8–18 digits that identifies one of your customers. Saved cards belong to it. |
| Card token | UPayments | Identifies one saved card. Returned by [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards). |

## Credentials and accounts

| Term | Meaning |
| :--- | :------ |
| **API Key** | Sent as `Authorization: Bearer {API Key}`. Found in the UPayments Dashboard under **Payment Gateway Details → Merchant API Detail**. |
| **Secret Key (HMAC)** | Signs your requests (`X-Signature`) and verifies UPayments webhooks. Found next to the API Key. Never sent in a request. |
| **Whitelabel** | Your own checkout. You choose the payment method with `paymentGateway.src`. A whitelabel API Key can't make non-whitelabel requests. |
| **Non-whitelabel** | The UPayments hosted payment page shows every enabled payment method. |
| **Merchant** | The UPayments account holder. In a multi-merchant payment the account that sends the request is the **main merchant**. |
| **Sub-merchant** | A merchant that receives part of a multi-merchant payment, identified by its IBAN (`extraMerchantData[].ibanNumber`). Some response values still use the older word `vendor` (for example `merchantType: "vendor"`). |
| **Sandbox** | The test environment, `https://sandboxapi.upayments.com/api/v1`. No real money moves. |
| **Production** | The live environment, `https://uapi.upayments.com/api/v1`. |
