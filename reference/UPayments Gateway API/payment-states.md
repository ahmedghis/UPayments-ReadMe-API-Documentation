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
This page lists the states a UPayments payment, authorization, refund and deposit can be in. It shows only the state changes that are documented for the API. Where a change or property is not documented, the table says **Not documented**; don't assume it. For how these states fit into the whole flow, see [Payment Lifecycle](https://developers.upayments.com/reference/payment-lifecycle).

## How to read a payment's state

* The state is the `result` field in the webhook and in [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) (`data.transaction.result`).
* **Whether a state is final comes from `isTerminalStatus`**, not from the `result` value alone: `1` in the webhook, `true` in Get Payment Status. Use the "Terminal" column below as guidance and always check `isTerminalStatus`.
* **Retry safe** below means: is it safe to start a **new** payment for the same order? Checking the status again with Get Payment Status is always safe.

## Payment states (Make Charge)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Processing: POST /charge, customer opens data.link
    Processing: NULL / Processing
    Processing --> PENDING: 3D Secure or extra verification (card)
    Processing --> CAPTURED: Customer pays, or KNET check (every 13 min) confirms
    PENDING --> CAPTURED: Verification completes
    Processing --> NOT_CAPTURED: Wrong card details or no KNET confirmation in time, or the link expired
    Processing --> CANCELED: Customer clicks Cancel (KNET)
    Processing --> FAILED: Declined by bank or risk engine (card)
    Processing --> ERROR: Cardholder takes no further action
    NOT_CAPTURED: NOT CAPTURED
```

Intermediate values such as `AUTHENTICATION_INITIATED` can be sent before the final result. A result can also be `NULL` or `Processing` while the payment is still being confirmed.

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| `NULL` / `Processing` (no result yet) | The payment was created and is being processed or confirmed. | None (payment just created). | `PENDING`, `CAPTURED`, `NOT CAPTURED`, `CANCELED`, `FAILED`, `ERROR`. | No | Keep the order *awaiting payment*. Wait for the webhook; check Get Payment Status later (KNET up to 13 minutes). | **No.** The payment can still be captured. |
| `AUTHENTICATION_INITIATED` | Intermediate status sent before the final result. | Not documented. | The final result (which values is not documented). | No | Store it but don't act on it. Never let it overwrite a terminal result. | **No.** |
| `PENDING` | Card payment waiting for 3D Secure or other verification, or an `MPGS_Connection_Timeout` occurred. | `NULL` / `Processing`. | `CAPTURED`. Other next states: Not documented. | No | Don't fail the order. Check Get Payment Status until terminal. | **No.** It may still become `CAPTURED`. |
| `CAPTURED` | Payment successful; funds taken from the customer. | `NULL` / `Processing`, `PENDING`; for authorizations, `AUTHORIZED` or `APPROVED` after Capture. | Not documented. | Treat as final success once `isTerminalStatus` is true. | Mark the order *paid* and fulfil it once. If the order was already closed, refund it with `requireApproval: 0`. | **No.** The customer has paid. |
| `NOT CAPTURED` | Payment not completed: wrong card details or no confirmation from KNET in time (KNET), or the payment link expired (any method). | `NULL` / `Processing`. | None. | **Yes** (documented for link expiry with `isTerminalStatus: true`). | Mark *payment failed*. Let the customer start a new payment. | **Yes**, once terminal. Create a new charge; a KNET link can't be reopened. |
| `CANCELED` | The customer clicked **Cancel** on the KNET page. | `NULL` / `Processing`. | Not documented. | Not documented; check `isTerminalStatus`. | Mark *payment failed* once terminal. Offer a new payment. | **Yes**, once `isTerminalStatus` is true. |
| `FAILED` | Card payment rejected by the issuing bank or a risk engine (for example code `05`, `51`, `54`, or `MSO_3D_SECURE`). | `NULL` / `Processing`. | Not documented. | Not documented; check `isTerminalStatus`. | Mark *payment failed* once terminal. Suggest another card; see [Decline codes](https://developers.upayments.com/reference/decline-codes). | **Yes**, once `isTerminalStatus` is true. |
| `ERROR` | The cardholder took no further action while paying. | `NULL` / `Processing`. | Not documented. | Not documented; check `isTerminalStatus`. | Mark *payment failed* once terminal. Offer a new payment. | **Yes**, once `isTerminalStatus` is true. |
| `REFUND` | A refund has been sent to the issuing bank. | Not documented. | Not documented. | Not documented. | Record the refund. Track it with the refund states below. | Not applicable. |

## Authorization states (Authorize, Capture, Void)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Held: POST /authorize, customer completes data.link
    Held: AUTHORIZED / APPROVED
    Held --> CAPTURED: POST /authorize/{order_id}/capture (full or partial)
    Held --> VOIDED: POST /authorize/{order_id}/void, or authorization expires (card)
```

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| `AUTHORIZED` | The amount is held (KNET: the customer is charged in full) and waits for Capture. | Authorization processing. | `CAPTURED` (Capture). After Void or expiry: Not documented. | No | Capture (up to the held amount) or Void before `AuthorizationExpiryInMinutes` (default 24 hours KNET, 7 days card). | **No.** Funds are already held. |
| `APPROVED` | Card authorization approved; the amount is held. | Authorization processing. | `CAPTURED` (Capture), `VOIDED` (Void, or expiry). | No | Same as `AUTHORIZED`. | **No.** |
| `CAPTURED` (after Capture) | The captured amount was collected. After a partial capture the rest is released (KNET: refunded). | `AUTHORIZED`, `APPROVED`. | Not documented. | Treat as final once `isTerminalStatus` is true. | Fulfil. A Void is now refused (`Transaction is partially captured`). | **No.** |
| `VOIDED` | The whole held amount was released without charging (card). | `APPROVED`. | Not documented. | Not documented; check `isTerminalStatus`. | Cancel the order or start a new payment. | **Yes**, once `isTerminalStatus` is true. |

The resulting `result` value for a KNET authorization that is voided or expires (the customer is refunded) is not documented.

## Refund states

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Initiated: POST /create-refund
    Initiated --> Refunded: Batch processing (every 4 hours)
    Initiated --> Cancelled: POST /delete-refund
```

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| **Initiated** | The refund request was received and waits for processing. With `requireApproval: 1` it also waits for approval in the UPayments Dashboard. | None (refund just created). | **Refunded**, **Cancelled** (Delete Refund). | No | Wait for the refund webhook (`notifyUrl`) or check [Get Single Refund Status](https://developers.upayments.com/reference/checkrefund). | **No.** Sending another refund creates a second (partial) refund. |
| **Refunded** | The refund was processed and sent to the customer's bank (`is_refunded: true`). KNET: credited within 4 hours; cards: up to 14 days. | **Initiated**. | None. | **Yes** | Record the refund date. It can't be cancelled. | Only for a new partial refund, within the remaining amount. |
| **Cancelled** | The refund was deleted while still Initiated. | **Initiated**. | None documented. | Not documented. | Create a new refund if you still need one. | **Yes**, after checking the refund status. |

## Deposit (settlement) states

| State | Meaning | Possible previous states | Allowed next states | Terminal | Recommended merchant action | Retry safe? |
| :---- | :------ | :----------------------- | :------------------ | :------- | :-------------------------- | :---------- |
| Not deposited (`deposited` false) | The payment is captured but not yet paid out to your bank account. | A `CAPTURED` payment. | Deposited. | Not documented. | Check [Get Deposit Status](https://developers.upayments.com/reference/checkdepositstatus) later. | Not applicable. |
| Deposited (`deposited` true) | The amount was paid to your bank account on `deposited_date`. | Not deposited. | None documented. | Not documented. | Reconcile with your bank statement and the [Sales Report](https://developers.upayments.com/reference/sales-report). | Not applicable. |
