---
title: 'Create Multi-merchant Refund'
excerpt: Creating Refund for Multi-merchant is done on 2 steps
deprecated: false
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

### Multi-merchants can create refunds on behalf of a sub-merchant

* Multi-merchant refunds are made from the respective sub-merchant accounts (Sub-merchant IBAN will identify the sub-merchant account from which the refund must be made)
* Multi-merchant refunds are possible only if there is sufficient 'Balance in Hand' in the sub-merchant's account
* If the balance is not sufficient in the Sub-merchant's UPay account, the Sub-merchant will have to top up their balance to process the refunds successfully
* The top up amount will be used for refund purposes only, and the remaining amount, if any, will be returned to the account within the next Deposit cycle.
* The refund will automatically reach your customer's account within 4 hours for K-NET transactions and up to 14 days for Credit Card, Apple Pay, Samsung Pay, Google Pay, and all other payment methods

<br />

### Step 1:

To process a multi-merchant refund, initiate a [single refund](https://developers.upayments.com/reference/refund) API call.

#### Request Model

```json Refund Request from sub merchants only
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
```json Refund Request from sub merchants and main merchant
{
    "orderId": "mv1GZnrG2l20221010125525514466916867376022022026038648992c2755f2",
    "totalPrice": 10,
    "customerFirstName": "Jhon",
    "customerEmail": "jhon@upayment.com",
    "customerMobileNumber": "+96512345678",
    "reference": "11223344",
    "notifyUrl": "https://upayments.com/en",
    "refundFromMainMerchant" : true
}
```

The response will return a `refundPayload `object containing the IBANs for each sub-merchant. To refund one or more sub-merchants, pass this same `refundPayload `object into your subsequent request and set `amountToRefund` for each merchant to the amount you want to refund.

#### Response Model

```json Response of Refund Request from sub merchants only
{
    "status": true,
    "message": "success",
    "data": {
        "orderId": "01a1e868c86812c342a028f54e4235d2",
        "isMultivendorRefund": true,
        "refundPayload": [
            {
                "refundRequestId": "WEVsTGo0ZTlOMg==",
                "ibanNumber": "KW91KFHO0000000000051010173254",
                "totalPaid": "10.000",
                "refundedAmount": 0,
                "remainingLimit": 10,
                "amountToRefund": 0,
                "merchantType": "vendor"
            },
            {
                "refundRequestId": "cThkdnYyWUJaMw==",
                "ibanNumber": "KW31NBOK0000000000002010177457",
                "totalPaid": "10.000",
                "refundedAmount": 0,
                "remainingLimit": 10,
                "amountToRefund": 0,
                "merchantType": "vendor"
            }
        ],
        "multivendor_refund_end_point": "https://sandboxapi.upayments.com/api/v1/create-multivendor-refund"
    }
}
```
```json Response of Refund Request from sub merchants and main merchant
{
    "status": true,
    "message": "success",
    "data": {
        "orderId": "01a1e868c86812c342a028f54e4235d2",
        "isMultivendorRefund": true,
        "refundPayload": [
            {
                "refundRequestId": "YTlLNTBueDFMQQ==",
                "ibanNumber": "KW74BBYN0000000000000222964021",
                "totalPaid": "10.000",
                "refundedAmount": 2.000,
                "remainingLimit": 8,
                "amountToRefund": 0,
                "merchantType": "main_vendor"
            },
            {
                "refundRequestId": "WEVsTGo0ZTlOMg==",
                "ibanNumber": "KW91KFHO0000000000051010173254",
                "totalPaid": "10.000",
                "refundedAmount": 0,
                "remainingLimit": 10,
                "amountToRefund": 0,
                "merchantType": "sub_vendor"
            },
            {
                "refundRequestId": "cThkdnYyWUJaMw==",
                "ibanNumber": "KW31NBOK0000000000002010177457",
                "totalPaid": "10.000",
                "refundedAmount": 0,
                "remainingLimit": 10,
                "amountToRefund": 0,
                "merchantType": "sub_vendor"
            }
        ],
        "multivendor_refund_end_point": "https://sandboxapi.upayments.com/api/v1/create-multivendor-refund"
    }
}
```

### Step 2:

If `isMultivendorRefund` is true in the single refund response, call the Create Multi-merchant Refund API (`POST /create-multivendor-refund`) and pass the refund payload that was received in that response.

**Endpoint:** `POST https://sandboxapi.upayments.com/api/v1/create-multivendor-refund` (production: `POST https://uapi.upayments.com/api/v1/create-multivendor-refund`). The `multivendor_refund_end_point` field in the step 1 response always returns the URL for the environment you are calling: sandbox in sandbox, production in production.

The request takes the following parameters:

| Input Parameter               | Type              | Length | Description                                                                                                                                              |
| :---------------------------- | :---------------- | :----- | :------------------------------------------------------------------------------------------------------------------------------------------------------- |
| orderId                       | string, mandatory | 255    | Pass order ID received in [Create Single Refund](https://developers.upayments.com/reference/refund) API. Single refund request must be created and sent. |
| refundPayload                 | array, mandatory  |        |                                                                                                                                                          |
| refundPayload.refundRequestId | string, mandatory | 255    | Pass refund request ID received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                        |
| refundPayload.ibanNumber      | string, mandatory | 255    | Pass Sub-merchant IBAN number received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                 |
| refundPayload.totalPaid       | string, mandatory | 255    | Pass total paid which is received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                      |
| refundPayload.refundedAmount  | float, mandatory  | 10,3   | Pass refunded amount received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                          |
| refundPayload.remainingLimit  | float, mandatory  | 10,3   | Pass the remaining amount received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                     |
| refundPayload.amountToRefund  | float, mandatory  | 10,3   | Amount to refund from this merchant, up to `remainingLimit`. Up to 3 decimal places for KWD.                                                                                                     |
| refundPayload.merchantType    | string, mandatory | 255    | One of `vendor`, `main_vendor` or `sub_vendor`. Use the merchant type received in [Create Single Refund](https://developers.upayments.com/reference/refund) API.                                            |
| receiptId                     | string, optional  | 255    | Your receipt ID. Stored with the refund.                                                                                                      |
| customerFirstName             | string, optional  | 255    | Pass customer first name                                                                                                                                 |
| customerEmail                 | string, optional  | 255    | Pass customer email address                                                                                                                              |
| customerMobileNumber          | string, optional  | 15     | Pass customer mobile number                                                                                                                              |
| reference                     | string, optional  | 255    | Your reference. Stored with the refund.                                                                                                                          |
| notifyUrl                     | string, optional  | 250     | URL that receives the refund webhook                                                                                                                    |

## Request Model

```json Multi Merchant Refund Request from sub merchants only
{
    "orderId": "01a1e868c86812c342a028f54e4235d2",
    "refundPayload": [
        {
            "refundRequestId": "WEVsTGo0ZTlOMg==",
            "ibanNumber": "KW91KFHO0000000000051010173254",
            "totalPaid": "10.000",
            "refundedAmount": 0,
            "remainingLimit": 10,
            "amountToRefund": 1,
            "merchantType": "vendor"
        },
        {
            "refundRequestId": "cThkdnYyWUJaMw==",
            "ibanNumber": "KW31NBOK0000000000002010177457",
            "totalPaid": "10.000",
            "refundedAmount": 0,
            "remainingLimit": 10,
            "amountToRefund": 1,
            "merchantType": "vendor"
        }
    ],
    "receiptId": "NHDBC55214",
    "customerFirstName": "Jhon Smith",
    "customerEmail": "jhonsmith@upayments.com",
    "customerMobileNumber": "+96512345678",
    "reference": "HCNHD1425KSM",
    "notifyUrl": "https://upayments.com"
}
```
```json Multi Merchant Refund Request from sub merchants and main merchant
{
    "orderId": "01a1e868c86812c342a028f54e4235d2",
    "refundPayload": [
        {
            "refundRequestId": "YTlLNTBueDFMQQ==",
            "ibanNumber": "KW74BBYN0000000000000222964021",
            "totalPaid": "10.000",
            "refundedAmount": 2.000,
            "remainingLimit": 8,
            "amountToRefund": 2,
            "merchantType": "main_vendor"
        },
        {
            "refundRequestId": "WEVsTGo0ZTlOMg==",
            "ibanNumber": "KW91KFHO0000000000051010173254",
            "totalPaid": "10.000",
            "refundedAmount": 0,
            "remainingLimit": 10,
            "amountToRefund": 1,
            "merchantType": "sub_vendor"
        },
        {
            "refundRequestId": "cThkdnYyWUJaMw==",
            "ibanNumber": "KW31NBOK0000000000002010177457",
            "totalPaid": "10.000",
            "refundedAmount": 0,
            "remainingLimit": 10,
            "amountToRefund": 1,
            "merchantType": "sub_vendor"
        }
    ],
    "receiptId": "NHDBC55214",
    "customerFirstName": "Jhon Smith",
    "customerEmail": "jhonsmith@upayments.com",
    "customerMobileNumber": "+96512345678",
    "reference": "HCNHD1425KSM",
    "notifyUrl": "https://upayments.com"
}
```

## Response Model

```json Multi Merchant Refund Response
{
    "status": true,
    "message": "success",
    "data": {
        "responseData": {
            "generated": [
                {
                    "generatedInvoiceId": "bHo0SmxubGE2dg==",
                    "amount": 1,
                    "orderId": "k4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
                    "refundOrderId": "HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWS",
                    "refundArn": "20230613132906948529208806612"
                },
                {
                    "generatedInvoiceId": "eUtZUjBNOWFxOQ==",
                    "amount": 1,
                    "orderId": "k4eJmnNR8pk4eJmnNR8pME3OdxVO6m20221010125525514466916880191941658236257649d20fa014b0HGHHDwCEVkIzdHmYmvbE1zg3SEytjmWSBUxEwUOEGGrGEyBs18p1HfX4LY4MGBvc",
                    "refundOrderId": "BUxEwUOEGGrGEyBs18p1HfX4LY4MGBvc",
                    "refundArn": "20230613132906948529208806612"
                }
            ],
            "dataTempered": [],
            "refundIssue": [],
            "insufficientBalance": []
        }
    }
}
```

**Data flow diagram for Multi-merchant refunds**

![Diagram of the refund flow for normal and multi-merchant invoices](https://files.readme.io/015708e-image.png)