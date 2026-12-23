---
api:
  file: upayments-api.json
  operationId: refund
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

### Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

#### Refund Management

##### Funding & Balance

To successfully process a refund, your UPayments account must have a sufficient Balance.

* **Insufficient Funds:** If your balance is too low, you must perform a top-up.

* **Top-up Usage:** Funds added via top-up are reserved strictly for refund processing.

* **Residual Funds:** Any remaining top-up balance will be automatically swept back to your settlement account during the next Deposit Cycle.

Processing TimelinesOnce processed, funds are typically credited to the customer within the following windows:

* K-NET: within 4 hours.

* Cards (MPGS/Cybersource): up to 14 days.

##### Gateway Retention Limits

Refunds can only be requested for transactions within the following historical windows:

| Payment Method     | Retention Period |
| :----------------- | :--------------- |
| K-NET              | 6 Months         |
| MPGS               | No restriction   |
| Cybersource (CYBS) | No restriction   |

##### Cancellation Policy

* **Eligible for Cancellation:** Refunds can only be deleted (canceled) if the status is Initiated. A refund sent with `requireApproval: 1` can't be deleted while it waits for approval, because it is created only after approval in the UPayments Dashboard.
* **Non-Cancellable:** Once the refund is refunded or deposited, the action is final and cannot be reversed.

> 🚧 You can send more than one refund for the same payment only as partial refunds, and the total of all refunds can't be more than the original payment amount. Refund amounts in KWD accept up to 3 decimal places.

> 🚧 KNET refunds are done within 4 hours of refund initiation

> 🚧 CC refunds are done within 14 days.

| Input Parameter        | Type              | Length     | Description                                                                                                                             |
| :--------------------- | :---------------- | :--------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| orderId                | string, mandatory | 255        | Pass the UPayments `order_id` or `refund_order_id` from [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) or the payment webhook. Both have the same value. Don't pass your own `order.id`. |
| totalPrice             | float, mandatory  | 10,3       | Enter refund amount                                                                                                                     |
| customerFirstName      | string, optional  | 255        | Pass the customer's first name                                                                                                          |
| customerEmail          | string, optional  | 255        | Pass the customer's email                                                                                                               |
| customerMobileNumber   | string, optional  | 15         | Pass the customer's mobile number                                                                                                       |
| reference              | string, optional  | 255        | Pass order reference                                                                                                                    |
| notifyUrl              | string, optional  | 250        | You will receive refund webhooks on this URL, in the same format as [payment webhooks](https://developers.upayments.com/reference/webhook)                                                                                                                   |
| requireApproval        | integer, optional | 0 or 1     | Pass `1` if the refund request needs to be approved; `0` (default) processes it directly. |
| refundReason           | string, optional  | 255        | Pass the refund reason<br />**Note:** required only when requireApproval is `1`                                                        |
| refundFromMainMerchant | boolean, optional | true/false | Pass this field only for multimerchant Refund if you want to refund from the main merchant also not only the sub merchants              |

## Request Model

```json Single Refund Request
{
    "orderId": "mv1GZnrG2l20221010125525514466916867376022022026038648992c2755f2",
    "totalPrice": 10,
    "customerFirstName": "Jhon",
    "customerEmail": "jhon@upayment.com",
    "customerMobileNumber": "+96512345678",
    "reference": "11223344",
    "notifyUrl": "https://upayments.com/en"
}
```

## Response Model

```json Single Refund Response
{
    "status": true,
    "message": "Refund invoice generated successfully",
    "data": {
        "orderId": "k4eJmnNR8pME3OdxVO6m202210101255255144669168674086486939107564899f80070d8HsUDgrRtCbzbuJFTdH9QyMLNkgaFcKMU",
        "refundOrderId": "HsUDgrRtCbzbuJFTdH9QyMLNkgaFcKMU",
        "refundArn": "202311074314067023726014116806"
    }
}
```

### Data flow diagram for refunds

![Diagram of the refund flow for normal and multi-merchant invoices](https://files.readme.io/d9894b3-image.png)