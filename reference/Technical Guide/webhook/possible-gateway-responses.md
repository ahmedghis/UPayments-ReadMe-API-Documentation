---
title: Possible Gateway Responses
excerpt: >-
  A comprehensive guide to understanding every potential transaction outcome,
  including success, failure, and intermediate states. This page details the
  technical reasons behind each status for both KNET and Credit Card payments,
  helping you map gateway results to your internal system logic.
deprecated: false
hidden: false
metadata:
  robots: index
---
> 📘 A result is final only when `isTerminalStatus` is true: for captured, refunded and expired payments, and for every KNET result of a whitelabel KNET payment. Other results, including `FAILED`, can still change. Authorizations can also show `PARTIAL_CAPTURE`. A partly refunded payment stays `CAPTURED` until the full amount is refunded. For how each result can change and what to do in each state, see [Payment State Reference](https://developers.upayments.com/reference/payment-states).

This guide provides a comprehensive overview of the transaction statuses and response codes you may encounter when integrating with the UPayments Gateway. These responses are categorized by payment method (KNET vs. Credit Card) and include technical reasons for each state.

### Transaction Status Overview

The `result` or `status` field in your API response or Webhook payload will indicate the final outcome of the transaction.

<Table align={["left","left","left"]}>
  <thead>
    <tr>
      <th>
        Status
      </th>

      <th>
        Payment Method
      </th>

      <th>
        Meaning
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        **CAPTURED**
      </td>

      <td>
        KNET / Credit Card
      </td>

      <td>
        The transaction was successful, and funds have been secured.
      </td>
    </tr>

    <tr>
      <td>
        **AUTHORIZED**
      </td>

      <td>
        KNET / Credit Card
      </td>

      <td>
        For Authorization transactions, the transaction has been successfully authorized but may require a capture API call step to become "CAPTURED".
      </td>
    </tr>

    <tr>
      <td>
        **APPROVED**
      </td>

      <td>
        Credit Card
      </td>

      <td>
        For Authorization transactions, the transaction has been successfully approved.
      </td>
    </tr>

    <tr>
      <td>
        **PENDING**
      </td>

      <td>
        Credit Card
      </td>

      <td>
        The transaction is awaiting a 3D Secure (3DS) challenge or additional verification or has encountered an `MPGS_Connection_Timeout`. It may still transition to a `Captured `status later.

        **Handling Late Captures:** If you receive a Captured webhook or response for an order you have already closed on your end, call the `Refund `API with `requireApproval` set to `0`. This bypasses manual dashboard approval and automates a direct refund to the customer.
      </td>
    </tr>

    <tr>
      <td>
        **NOT CAPTURED**
      </td>

      <td>
        KNET
      </td>

      <td>
        The transaction was not completed, often due to incorrect card details or a timeout.
      </td>
    </tr>

    <tr>
      <td>
        **CANCELED**
      </td>

      <td>
        KNET
      </td>

      <td>
        The customer explicitly clicked the "Cancel" button on the KNET gateway page.
      </td>
    </tr>

    <tr>
      <td>
        **FAILED**
      </td>

      <td>
        Credit Card
      </td>

      <td>
        The transaction was rejected by the issuing bank or risk engine, or insufficient funds.
      </td>
    </tr>

    <tr>
      <td>
        **REFUND**
      </td>

      <td>
        KNET / Credit Card
      </td>

      <td>
        The Refund has been sent to the bank issuer.
      </td>
    </tr>

    <tr>
      <td>
        **VOIDED**
      </td>

      <td>
        Credit Card
      </td>

      <td>
        An authorized (APPROVED) transaction has been **canceled** before the capture process was initiated
      </td>
    </tr>

    <tr>
      <td>
        **ERROR**
      </td>

      <td>
        KNET / Credit Card
      </td>

      <td>
        No further action taken by the cardholder when proceeding with the payment.
      </td>
    </tr>
  </tbody>
</Table>

***

### Common Status Scenarios and Reasons

#### 1. KNET (Local Debit Cards)

- **CAPTURED:**
  - **Reason:** The customer successfully completed the payment on the KNET portal.
  - **Automation:** If a successful result is not immediate, a system **CRON job** runs every 13 minutes to verify the status with KNET and update it to `CAPTURED`.
- **NOT CAPTURED:**
  - **Reason:** Customer entered incorrect card details (e.g., wrong PIN or expiration).
  - **Reason:** The system failed to receive a success confirmation from KNET within the monitoring window.
- **CANCELED:**
  - **Reason:** The customer clicked "Cancel" on the KNET page.

#### 2. Credit Cards (Mastercard / Visa / Digital Wallets)

- **FAILED:**
  - **Reason (Decline):** The bank rejected the charge (e.g., Response Code `05: Do not honour`).
  - **Reason (Expired):** The card has passed its expiration date (Response Code `54: Expired card`).
  - **Reason (Risk):&#x20;**&#x55;Payments or Bank Issuer's or Payment Gateway's risk engine rejected the transaction due to rule violations, such as `MSO_3D_SECURE` (failed authentication) or `MSO_IP_COUNTRY` restrictions.

***

### Gateway Response Codes & Explanations

For common error response codes, when a transaction is not successful, the gateway provides specific codes to help diagnose the failure, for more details go to <Anchor target="_blank" href="https://developers.upayments.com/reference/decline-codes">Full Error Code page</Anchor>

| Gateway Code | Result     | Explanation                                                                  |
| :----------- | :--------- | :--------------------------------------------------------------------------- |
| **00**       | Successful | Transaction Approved.                                                        |
| **05**       | Fail       | **Do Not Honour:** Failed security check or frozen/depleted funds.           |
| **14**       | Fail       | **Invalid Card Number:** The credit card number does not exist.              |
| **51**       | Fail       | **Insufficient Funds:** Customer lacks the balance to complete the charge.   |
| **54**       | Fail       | **Expired Card:** Customer should use an alternate card.                     |
| **61**       | Fail       | **Exceeds Withdrawal Limit:** Transaction exceeds the customer's card limit. |
| **72**       | Fail       | **UNSPECIFIED_FAILURE:** Temporary bank system error.                        |
| **82**       | Fail       | **CVV Validation Error:** Incorrect security code entered.                   |
| **94**       | Fail       | **Duplicate Transaction:** Transmission appears to be a duplicate.           |
| **AA**       | Fail       | **PG_UNSPECIFIED_FAILURE:** General system error.                            |
| **BB**       | Fail       | **ACQUIRER_SYSTEM_ERROR:** The bank's system is temporarily unavailable.     |

***

### Integration Best Practices

1. **Webhook as Source of Truth:** Always rely on your `notificationUrl`**&#x20;(webhook)** to receive the final terminal status, as it captures the result even if the customer closes their browser before redirection.
2. **Status Inquiry Fallback:** Use the **Get Payment Status API** to reconcile transactions if a webhook is delayed or not received.
3. **Handling "Processing" (NULL Result):** If the result is `NULL` `Pending` or `Processing`Do not treat it as a failure, wait for the system CRON job to finalize the status (up to 13 minutes for KNET).
