---
title: Payment State Reference
excerpt: Every payment, authorization, refund and deposit state - what it means, how it can change, whether it is final, and what to do.
deprecated: false
hidden: false
metadata:
  title: UPayments Payment State Reference
  description: Reference for UPayments payment result values and refund and deposit states - meaning, documented previous and next states, terminal status, recommended merchant action and retry safety.
  robots: index
next:
  description: ''
---
This page lists the states a UPayments payment, authorization, refund and deposit can be in. It shows only state changes confirmed for the API. Where a change or property is not confirmed, the table says **Not documented**; don't assume it. For how these states fit into the whole flow, see [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle).

## How to read a payment's state

* The state is the `result` field in the webhook and in [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) (`data.transaction.result`).
* **Only `isTerminalStatus` tells you a payment is final**: `1` in the webhook, `true` in Get Payment Status. It is true only when the payment is **captured** (fully or partially), **refunded** (fully or partially) or **expired**, with one exception: for a **whitelabel KNET** payment, every KNET result is terminal.
* Any other result (for example `PENDING`, `FAILED`, `CANCELED`, `ERROR`) is not final: the payment can still change until it is captured or the payment link expires.
* **Retry safe** below means: is it safe to start a **new** payment for the same order? Checking the status again with Get Payment Status is always safe.

## Payment states (Make Charge)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> InProgress: POST /charge, customer opens data.link
    InProgress: Not final (PENDING, AUTHENTICATION_INITIATED, FAILED, CANCELED, ERROR, ...)
    InProgress --> CAPTURED: Customer pays
    InProgress --> Expired: Payment link expires
    Expired: NOT CAPTURED (expired)
    InProgress --> KnetFinal: Whitelabel KNET returns any result
    KnetFinal: Any KNET result (final)
    CAPTURED --> REFUND: Merchant refunds
    CAPTURED --> PartiallyRefunded: Merchant refunds part
    PartiallyRefunded: Partially Refunded
    PartiallyRefunded --> REFUND: Merchant refunds the rest
```

A typical card payment goes `PENDING` → `AUTHENTICATION_INITIATED` → `CAPTURED` or `NOT CAPTURED`. `PENDING` is never sent in a webhook; you see it only from Get Payment Status.

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| `NULL` / `Processing` (no result yet) | The payment was created and is being processed or confirmed. | None (payment just created). | Any other result. | No | Keep the order *awaiting payment*. Wait for the webhook; check Get Payment Status later (KNET up to 13 minutes). | **No.** |
| `PENDING` | The payment is not finished: waiting for 3D Secure or other verification, or an `MPGS_Connection_Timeout` occurred. Only returned by Get Payment Status, never in a webhook. | Payment created. | Usually `AUTHENTICATION_INITIATED`; then any other result until the payment is captured or expires. | No | Don't fail the order. Check Get Payment Status until terminal. | **No.** It can still be captured. |
| `AUTHENTICATION_INITIATED` | Card authentication has started. | Usually `PENDING`. | Usually `CAPTURED` or `NOT CAPTURED`. | No | Store it but don't act on it. Never let it overwrite a terminal result. | **No.** |
| `FAILED` | The card payment was rejected by the issuing bank or a risk engine (for example code `05`, `51`, `54`, or `MSO_3D_SECURE`). | `PENDING`, `AUTHENTICATION_INITIATED`, payment created. | `CAPTURED`, or `NOT CAPTURED` when the link expires. | No | Keep the order *awaiting payment*: the payment can still change until it is captured or the link expires. See [Decline codes](https://developers.upayments.com/reference/decline-codes). | **No**, until the payment is terminal. |
| `CANCELED` | The customer clicked **Cancel** on the KNET page. | Payment created. | Non-whitelabel: `CAPTURED`, or `NOT CAPTURED` when the link expires. Whitelabel KNET: none. | Whitelabel KNET: **Yes**. Otherwise: No. | Whitelabel KNET: mark *payment failed*. Otherwise wait for a terminal result. | **Yes** once terminal (a KNET link can't be reopened, so create a new charge). |
| `ERROR` | The cardholder took no further action while paying. | Payment created. | `CAPTURED`, or `NOT CAPTURED` when the link expires. | No (whitelabel KNET: Yes) | Wait for a terminal result. | **No**, until the payment is terminal. |
| `NOT CAPTURED` | The payment was not completed: wrong card details or no confirmation from KNET in time, or the payment link **expired**. | Any non-final result. | Not final: `CAPTURED`, or `NOT CAPTURED` (expired). Final: none. | **Yes** when the link expired, or for whitelabel KNET. Otherwise No. | Once terminal: mark *payment failed* and let the customer start a new payment. | **Yes** once terminal. Create a new charge. |
| `CAPTURED` | Payment successful; funds taken from the customer. | Any non-final result; for authorizations, `AUTHORIZED` or `APPROVED` after Capture. | `REFUND` or `Partially Refunded`, only when you request a refund. | **Yes** | Mark the order *paid* and fulfill it once. If the order was already closed, refund it with `requireApproval: 0`. | **No.** The customer has paid. |
| `Partially Refunded` | Part of a captured payment was refunded. | `CAPTURED`, `PARTIAL_CAPTURE`. | `REFUND` when you refund the rest. | **Yes** | Record the refunded amount. Further partial refunds are allowed up to the original amount. | Not applicable. |
| `REFUND` | The payment was refunded; the refund was sent to the issuing bank. | `CAPTURED`, `Partially Refunded`, `PARTIAL_CAPTURE`. | None. | **Yes** | Record the refund. | Not applicable. |

## Authorization states (Authorize, Capture, Void)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Held: POST /authorize, customer completes data.link
    Held: AUTHORIZED / APPROVED
    Held --> CAPTURED: Full capture
    Held --> PartiallyCaptured: Partial capture
    PartiallyCaptured: PARTIAL_CAPTURE
    PartiallyCaptured --> REFUND: Merchant refunds
    PartiallyCaptured --> PartiallyRefunded2: Merchant refunds part
    PartiallyRefunded2: Partially Refunded
    Held --> VOIDED: Void, or authorization expires
```

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| `AUTHORIZED` | The amount is held (KNET: the customer is charged in full) and waits for Capture or Void. | Authorization created. | `CAPTURED`, `PARTIAL_CAPTURE`, `VOIDED`. | No | Capture (up to the held amount) or Void before `AuthorizationExpiryInMinutes` (default 24 hours KNET, 7 days card). | **No.** Funds are already held. |
| `APPROVED` | Card authorization approved; the amount is held. | Authorization created. | `CAPTURED`, `PARTIAL_CAPTURE`, `VOIDED`. | No | Same as `AUTHORIZED`. | **No.** |
| `CAPTURED` | The full held amount was collected. | `AUTHORIZED`, `APPROVED`. | `REFUND` or `Partially Refunded`, only when you request a refund. | **Yes** | Fulfill the order. | **No.** |
| `PARTIAL_CAPTURE` | Less than the held amount was collected; the rest was released (KNET: refunded). | `AUTHORIZED`, `APPROVED`. | `REFUND` or `Partially Refunded`, only when you request a refund. | **Yes** | Fulfill the order for the captured amount. A Void is now refused (`Transaction is partially captured`). | **No.** |
| `VOIDED` | The whole held amount was released without charging (KNET: refunded to the customer), by Void or because the authorization expired. | `AUTHORIZED`, `APPROVED`. | None documented. | Not marked terminal (`isTerminalStatus` is true only for captured, refunded and expired payments). | Cancel the order or start a new payment. | **Yes.** The hold no longer exists. |

## Refund states

[Get Single Refund Status](https://developers.upayments.com/reference/checkrefund) returns `is_refunded` (`true` or `false`) and `refunded_date`:

```json
{
  "status": true,
  "message": "Response received successfully",
  "data": {
    "is_refunded": false,
    "refunded_date": null
  }
}
```

```mermaid
stateDiagram-v2
    direction LR
    [*] --> NotRefunded: POST /create-refund
    NotRefunded: Not refunded yet (is_refunded false)
    NotRefunded --> Refunded: Batch processing (every 4 hours)
    Refunded: Refunded (is_refunded true)
    NotRefunded --> Cancelled: POST /delete-refund
    Cancelled: REFUND CANCELLED
```

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| **Not refunded yet** (`is_refunded: false`, `refunded_date: null`) | The refund request was received (status Initiated) and waits for processing. A refund sent with `requireApproval: 1` first waits for approval in the UPayments Dashboard; the API shows it the same way. | None (refund just created). | **Refunded**; **Canceled** with Delete Refund (not while it waits for approval). | No | Wait for the refund webhook (`notifyUrl`) or check Get Single Refund Status. | **No.** Sending another refund creates a second (partial) refund. |
| **Refunded** (`is_refunded: true`) | The refund was processed and sent to the customer's bank on `refunded_date`. KNET: credited within 4 hours; cards: up to 14 days. | Not refunded yet. | None. | **Yes** | Record the refund date. It can't be canceled. | Only for a new partial refund, within the remaining amount. |
| **Canceled** (`REFUND CANCELLED`) | The refund was deleted while still Initiated; it shows `REFUND CANCELLED`. | Not refunded yet. | None documented. | Not documented. | Create a new refund if you still need one. | **Yes**, after checking the refund status. |

## Deposit (settlement) states

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| Not deposited (`deposited` false) | The payment is captured but not yet paid out to your bank account. | A `CAPTURED` payment. | Deposited. | No | Check [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) later. | Not applicable. |
| Deposited (`deposited` true) | The amount was paid to your bank account on `deposited_date`. | Not deposited. | None. | **Yes** | Reconcile with your bank statement and the [Sales Report](https://developers.upayments.com/reference/sales-report). | Not applicable. |
