---
title: Payment Lifecycle
excerpt: How a UPayments payment moves from creation to settlement, refund and reconciliation, and which signal to trust for each decision.
deprecated: false
hidden: false
metadata:
  title: UPayments Payment Lifecycle
  description: End-to-end UPayments payment lifecycle with sequence diagrams - payment creation, redirect, webhook, server-side verification, status changes, order confirmation, refunds, reconciliation and exception handling.
  robots: index
next:
  description: ''
---
This page follows one payment from creation to settlement and shows which signal you should trust at each step. For every result value and the changes between them, see [Payment State Reference](https://developers.upayments.com/reference/payment-states). Terms are defined in [Terminology](https://developers.upayments.com/reference/terminology).

## Which signal decides what

UPayments gives you five signals about a payment. They are not equally reliable.

| Signal | Where it comes from | Use it for | Can it confirm payment? |
| :----- | :------------------ | :--------- | :---------------------- |
| **API response** to `POST /charge` or `POST /authorize` | Your server's call to UPayments | Getting `data.link` and starting checkout | **No.** It only means the payment was created. |
| **Browser redirect** to `returnUrl` / `cancelUrl` | The customer's browser | Showing the customer a result page | **No.** The customer can close the browser, repeat or edit the redirect. |
| **Webhook** to `notificationUrl` | UPayments server → your server, signed with `X-Signature` | Updating your order as soon as the result is known | **Yes**, after you validate the signature and `isTerminalStatus` is `1`. |
| **Get Payment Status** (`GET /get-payment-status/{track_id}`) | Your server's call to UPayments | Confirming before fulfillment, and when a webhook is missing or unclear | **Yes**, when `isTerminalStatus` is `true`. |
| **Your internal order status** | Your database | Your own fulfillment and customer service | Only reflects what you recorded from the two signals above. |

**Rule:** change an order to *paid* only from a signed webhook or a Get Payment Status response that shows `result` = `CAPTURED` and a terminal status. If the two ever disagree, call Get Payment Status again and use its latest answer.

The **Auto Deduct** API has no checkout page and no redirect: it charges a saved card, returns the result in its own response (`data.transaction.result`) and doesn't send a webhook. Use [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) to confirm the result.

## The full flow

```mermaid
sequenceDiagram
    autonumber
    actor C as Customer (browser or app)
    participant M as Merchant server
    participant U as UPayments
    participant P as Payment page (KNET / card / wallet)

    C->>M: Checkout
    M->>M: Create order (status: awaiting payment)
    M->>U: POST /charge (signed: X-Timestamp, X-Signature)
    U-->>M: data.link
    M-->>C: Redirect to data.link
    C->>P: Enter card details / approve payment
    P-->>U: Payment result
    par Server-to-server
        U->>M: Webhook POST to notificationUrl (signed)
        M->>M: Validate X-Signature, skip duplicates
        M->>M: Record result
    and Browser
        U-->>C: Redirect to returnUrl (CAPTURED) or cancelUrl (any other result)
        C->>M: Load result page
    end
    M->>U: GET /get-payment-status/{track_id}
    U-->>M: result + isTerminalStatus
    M->>M: CAPTURED and terminal → mark order paid and fulfill
    M-->>C: Show order status from your database
```

## 1. Payment initialization

Your **server** calls [Make Charge](https://developers.upayments.com/reference/addcharge) (`POST /charge`) with the order, `returnUrl`, `cancelUrl` and `notificationUrl`, signed with your Secret Key (HMAC). Store the order first with your own `order.id` and `reference.id`, so you can match every later signal to it.

* The response gives you `data.link`. Nothing has been charged yet.
* Each request creates a new payment. Reusing `order.id` is not rejected, so do not resend a charge in an automatic loop. If it timed out (25 seconds) you never received a payment link, so the customer can't pay that charge; create a new one to get a new link.
* For a hold-then-charge flow, call [Authorize](https://developers.upayments.com/reference/authorize) (`POST /authorize`) instead.

## 2. Customer redirection

Send the customer to `data.link`.

* **Non-whitelabel:** the UPayments hosted page shows every payment method enabled for you.
* **Whitelabel:** you chose the method with `paymentGateway.src`, so the customer goes straight to that method (for example the KNET page).
* The link expires after `paymentLinkExpiryInMinutes` (default 30 minutes). A whitelabel KNET link expires after 7 minutes and can be opened only once; opening it again fails with `duplicate merchant track ID`.

## 3. Customer payment interaction

The customer pays on the payment page. Depending on the method, this can include 3D Secure, a KNET PIN or a wallet approval. While this happens, the result can be empty (`NULL` / `Processing`), `PENDING`, `AUTHENTICATION_INITIATED`, or even `FAILED`, `CANCELED` or `ERROR`. None of these is final: until the payment is captured or the link expires, it can still change (except for whitelabel KNET, where every KNET result is final).

## 4. Return URL handling

When the customer finishes, UPayments redirects the browser:

* `returnUrl` for a `CAPTURED` payment;
* `cancelUrl` for every other result (for example `NOT CAPTURED`, `CANCELED`, `FAILED`).

The query string can include `payment_id`, `result`, `tran_id`, `track_id`, `order_id`, `payment_type`, `transaction_date` and `trn_udf`. Use it to show the customer a page and to read `track_id`. **Do not** mark the order paid from the redirect: confirm with the webhook or Get Payment Status (step 6). The customer may never reach this page, for example if they close the browser.

## 5. Webhook notification

UPayments sends a `POST` to your `notificationUrl` when a payment succeeds, fails or errors. Your handler must:

1. Read the raw body (`key=value` pairs, not URL-encoded, not JSON) before any parser runs.
2. Reject it if `X-Timestamp` is more than 1 minute old, then validate `X-Signature` ([how](https://developers.upayments.com/reference/validating-incoming-webhook-signatures)) and reject the request if it does not match.
3. Store the event once under the key `track_id` + `result` + `isTerminalStatus`, and skip one you already have. (`track_id` alone is not enough: the intermediate and final results share it.)
4. Never let a non-terminal or older notification overwrite a terminal result you already stored.
5. Return HTTP 200, including for duplicates, well within the 25-second timeout.

The same payment can be notified more than once (for example an intermediate status before the final one). A failed delivery is **not retried**, so step 6 is your safety net.

## 6. Server-side payment verification

Call [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) with the `track_id`:

* before fulfilling an order;
* when the webhook has not arrived;
* when the webhook and the redirect disagree.

Act only when `isTerminalStatus` is `true`. It is true only when the payment is captured, refunded or expired, and for every KNET result of a whitelabel KNET payment. If it is `false`, wait and check again later; KNET results can take up to 13 minutes to be finalized. Respect the 800 requests per minute limit and use exponential backoff.

```mermaid
sequenceDiagram
    participant M as Merchant server
    participant U as UPayments
    Note over M: No terminal result yet<br/>(webhook missing, or result not final)
    loop Until isTerminalStatus is true
        M->>U: GET /get-payment-status/{track_id}
        U-->>M: result, isTerminalStatus
        alt isTerminalStatus = true
            M->>M: Record final result
        else isTerminalStatus = false
            M->>M: Wait (exponential backoff), check again
        end
    end
```

## 7. Payment status transitions

A payment's `result` changes as it is processed. Only the changes documented for the API are listed in [Payment State Reference](https://developers.upayments.com/reference/payment-states). Two rules apply to every payment:

* Treat a result as final only when `isTerminalStatus` is `1` / `true`: captured, refunded or expired payments, and every result of a whitelabel KNET payment.
* Never move an order back from a terminal state because of a later non-terminal notification.

## 8. Order confirmation

Map the verified payment result to your own order status. A simple mapping:

| Verified payment result | Suggested internal order status | What to do |
| :---------------------- | :------------------------------ | :--------- |
| No terminal result yet | Awaiting payment | Wait for the webhook; check Get Payment Status later. Don't fulfill. |
| `CAPTURED`, terminal | Paid | Fulfill the order once. |
| `AUTHORIZED` / `APPROVED` (Authorization flow) | Payment held | Capture or void before the authorization expires. |
| `FAILED`, `CANCELED`, `ERROR` or `NOT CAPTURED`, **not** terminal | Awaiting payment | Don't fail the order yet; the customer can still pay until the link expires. |
| `NOT CAPTURED` terminal (link expired), or any terminal failure of a whitelabel KNET payment | Payment failed | Release stock; let the customer start a new payment. |
| `PARTIAL_CAPTURE` (Authorization flow) | Partly paid | Fulfill for the captured amount. |
| `REFUND` | Refunded | The full amount was refunded. After a partial refund the result stays `CAPTURED`, so record partial refunds from your own refund requests. |
| `CAPTURED` for an order you already closed | Late payment | Refund it (step 9) or reopen the order. |

## 9. Refund processing

```mermaid
sequenceDiagram
    participant M as Merchant server
    participant U as UPayments
    participant B as Customer's bank
    M->>U: POST /create-refund (orderId, totalPrice, notifyUrl)
    U-->>M: Request received (refund status Initiated)
    Note over U: Refunds are processed in batches every 4 hours
    opt Before processing (status still Initiated)
        M->>U: POST /delete-refund
        U-->>M: Refund canceled
    end
    U->>B: Refund sent to issuer
    U->>M: Refund webhook to notifyUrl
    M->>U: GET /check-refund/{order_id}
    U-->>M: is_refunded, refunded_date
```

* Your UPayments balance must cover the refund; otherwise you need a top-up.
* A payment can be refunded more than once only with partial refunds, and the total can't be more than the original amount. Check the refund status before you retry a refund request.
* `requireApproval: 1` holds the refund for approval in the UPayments Dashboard; `0` (default) processes it directly.
* A refund can be canceled only while it is **Initiated**. Once it is **Refunded** it is final. With `requireApproval: 1`, there is nothing to cancel through the API until the refund is approved.
* Customers receive KNET refunds within 4 hours and card refunds within 14 days. KNET payments can be refunded for 6 months.
* Multi-merchant payments use a two-step flow: [Create Refund](https://developers.upayments.com/reference/refund), then [Create Multi-merchant Refund](https://developers.upayments.com/reference/multi-merchant-refund). To refund every payment with one reference, use [Bulk Refund by Reference](https://developers.upayments.com/reference/bulk-refund-by-reference-api).

## 10. Reconciliation and exception handling

**Settlement.** Captured payments are deposited to your bank account (in KWD, on the next business day for converted currencies). Check a payment with [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) (`deposited`, `deposited_date`), and list sales with [Sales Report](https://developers.upayments.com/reference/sales-report).

**Scheduled reconciliation.** Run a background job that calls Get Payment Status for every order still *awaiting payment* after its link has expired, and for every order whose webhook you never received.

| Exception | What happened | What to do |
| :-------- | :------------ | :--------- |
| Redirect arrived, no webhook | Webhook delivery failed (not retried) | Call Get Payment Status with the `track_id` from the redirect. |
| Webhook arrived, no redirect | Customer closed the browser | Nothing extra; the webhook is enough once verified. |
| Webhook says `CAPTURED` but redirect went to `cancelUrl` | Signals disagree | Call Get Payment Status and use its terminal result. |
| Result empty, `PENDING` (Get Payment Status only), `AUTHENTICATION_INITIATED`, or a failure that is not terminal | Payment still in progress | Don't fail the order; check again (KNET up to 13 minutes) until it is captured or expires. |
| `CAPTURED` after you closed the order | Late capture | Refund it with `requireApproval: 0`. |
| Same webhook received twice | Duplicate or intermediate notification | Skip it by its event key (`track_id` + `result` + `isTerminalStatus`); return HTTP 200. |
| `POST /charge` timed out | No payment link was returned, so the customer couldn't pay | Create a new charge and redirect the customer to the new link. |
| KNET link opened twice | `duplicate merchant track ID` | Create a new charge for each attempt. |
| HTTP 429 | Over 800 requests per minute | Back off exponentially. |
| Refund rejected for balance | Insufficient balance | Top up, then retry after checking the refund status. |
| Authorization not captured in time | Authorization expired (`VOIDED`) | Funds are released or refunded automatically; create a new payment if you still need one. |
