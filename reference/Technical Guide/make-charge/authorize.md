---
title: Authorize
excerpt: 'End Point: **https://sandboxapi.upayments.com/api/v1/charge**'
deprecated: false
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Overview

Overview

> 📘 Request Header
> 
> Add "Authorization": "Bearer {Token}" to the request header.

## Request Model

The request is a POST request with the following parameters:

[block:parameters]
{
  "data": {
    "h-0": "Input Parameter",
    "h-1": "Type",
    "h-2": "Length",
    "h-3": "Description",
    "0-0": "products",
    "0-1": "object, optional",
    "0-2": "",
    "0-3": "",
    "1-0": "products. name",
    "1-1": "string, optional",
    "1-2": "255",
    "1-3": "Pass product name here",
    "2-0": "products.description",
    "2-1": "string, optional",
    "2-2": "255",
    "2-3": "Pass product description here",
    "3-0": "products.price",
    "3-1": "float, optional",
    "3-2": "7",
    "3-3": "Pass product price here",
    "4-0": "products.quantity",
    "4-1": "integer, optional",
    "4-2": "7",
    "4-3": "Pass quantity here",
    "5-0": "order",
    "5-1": "object, mandatory",
    "5-2": "",
    "5-3": "",
    "6-0": "order.id",
    "6-1": "string, mandatory",
    "6-2": "40",
    "6-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "7-0": "order.reference",
    "7-1": "string, optional",
    "7-2": "255",
    "7-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "8-0": "order.description",
    "8-1": "string, mandatory",
    "8-2": "500",
    "8-3": "Refers to the order description",
    "9-0": "order.currency",
    "9-1": "string, mandatory",
    "9-2": "3",
    "9-3": "",
    "10-0": "order.amount",
    "10-1": "float, mandatory",
    "10-2": "22",
    "10-3": "The amount you are seeking to charge the customer accepts decimal values e.g. 2.50.",
    "11-0": "paymentGateway",
    "11-1": "object, (Mandatory if you are **White label user**)",
    "11-2": "",
    "11-3": "",
    "12-0": "paymentGateway.src",
    "12-1": "string, (Mandatory if you are **White label user**)",
    "12-2": "11 (maximum)",
    "12-3": "You need to pass payment source here like ** cc, ** ",
    "13-0": "operationType",
    "13-1": "string, optional",
    "13-2": "",
    "13-3": "You need to pass payment source here like **authorize, capture, and void**",
    "14-0": "authorizeId",
    "14-1": "string, optional",
    "14-2": "",
    "14-3": "You have to pass the **order_id** which you received in the webhook.  \n**Note: Once you authorize the transaction after that you have to pass the authorizeId**",
    "15-0": "language",
    "15-1": "string, mandatory",
    "15-2": "2",
    "15-3": "**en** to display the checkout page in English  \n**ar** to display the checkout page in Arabic",
    "16-0": "[tokens](https://developers.upayments.com/reference/createcustomeruniquetoken)",
    "16-1": "object, mandatory",
    "16-2": "",
    "16-3": "",
    "17-0": "[tokens.customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)",
    "17-1": "integer, optional",
    "17-2": "8 (minimum)",
    "17-3": "Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.",
    "18-0": "reference",
    "18-1": "object, mandatory",
    "18-2": "",
    "18-3": "",
    "19-0": "reference.id",
    "19-1": "string, mandatory",
    "19-2": "150",
    "19-3": "Refers to the order or transaction ID in your own system we will save your ID for our reference.",
    "20-0": "customer",
    "20-1": "object, optional",
    "20-2": "",
    "20-3": "",
    "21-0": "customer.uniqueId",
    "21-1": "string, optional",
    "21-2": "150",
    "21-3": "Pass customer unique ID for our reference",
    "22-0": "customer.name",
    "22-1": "string, optional",
    "22-2": "50",
    "22-3": "Pass customer name for our reference",
    "23-0": "customer.email",
    "23-1": "string, optional",
    "23-2": "50",
    "23-3": "Pass customer email address here. If **notificationType  = email**  customer will receive the payment receipt on this email address.",
    "24-0": "customer.mobile",
    "24-1": "string, optional",
    "24-2": "15",
    "24-3": "Pass customer phone number here. If **notificationType.mobile** is **true** customer will receive the payment sms on this mobile number.",
    "25-0": "customerExtraData",
    "25-1": "string, optional",
    "25-2": "",
    "25-3": "We can pass any User Define Data (UDF) here",
    "26-0": "[extraMerchantData](https://developers.upayments.com/reference/multi-vendor-api)",
    "26-1": "object, optional",
    "26-2": "",
    "26-3": "",
    "27-0": "extraMerchantData.amount",
    "27-1": "float, optional",
    "27-2": "10",
    "27-3": "Pass merchant transaction amount.",
    "28-0": "extraMerchantData.knetCharge",
    "28-1": "float, optional",
    "28-2": "2,2",
    "28-3": "**Main vendor Knet charge rate** for the sub vendor. This is the merchant's (main vendor) commission for each transaction from the sub-vendor. This amount is credited to the main vendor",
    "29-0": "extraMerchantData.knetChargeType",
    "29-1": "string, optional",
    "29-2": "10",
    "29-3": "Knet charge type (**fixed** or **percentage**)",
    "30-0": "extraMerchantData.ccCharge",
    "30-1": "float, optional",
    "30-2": "2,2",
    "30-3": "**Main vendor Credit Card charge rate** for the sub-vendor.  This is the merchants' (main vendor) commission for each transaction from the sub-vendor. (Includes MasterCard, Visa, Samsung Pay, Google Pay, and Apple Pay). This amount is credited to the main vendor",
    "31-0": "extraMerchantData.ccChargeType",
    "31-1": "string, optional",
    "31-2": "10",
    "31-3": "CreditCard charge type (**fixed** or **percentage**)",
    "32-0": "extraMerchantData.ibanNumber",
    "32-1": "string, optional",
    "32-2": "25",
    "32-3": "Sub-vendor IBAN Numbers. Defines which Sub vendor Bank account to deposit the Order amount after commisions are deducted.",
    "33-0": "returnUrl",
    "33-1": "string, mandatory",
    "33-2": "250",
    "33-3": "The return URL you like to have the successful payment",
    "34-0": "cancelUrl",
    "34-1": "string, mandatory",
    "34-2": "250",
    "34-3": "The cancel URL you like to have the cancel or failure payment",
    "35-0": "[notificationUrl](https://developers.upayments.com/reference/webhook)",
    "35-1": "string, mandatory",
    "35-2": "250",
    "35-3": "The notification URL will receive the [webhook ](https://developers.upayments.com/reference/webhook)data"
  },
  "cols": 4,
  "rows": 36,
  "align": [
    "left",
    "left",
    "left",
    "left"
  ]
}
[/block]


```json Authorize
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    },
    "paymentGateway": {
        "src": "cc"
    },
  	"operationType":"authorize",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336",
    "customerExtraData": "User define data"
}
```
```json Capture
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    },
    "paymentGateway": {
        "src": "cc"
    },
  	"operationType":"capture",
  	"authorizeId":"0196f7441ff72e0c64f9eae0bd33824c",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336",
    "customerExtraData": "User define data"
}
```
```json Void
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    },
    "paymentGateway": {
        "src": "cc"
    },
  	"operationType":"void",
  	"authorizeId":"0196f7441ff72e0c64f9eae0bd33824c",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336",
    "customerExtraData": "User define data"
}
```

## Response Model

```json Authorize
{
    "status": true,
    "message": "Payment link generated successfully",
    "data": {
        "link": "https://apiv2.upayments.com/merchant/?session_id=202512111222051133777739181365135013145408991719",
        "trackId": "0196f742cbf14df7ab66a9955b67d2f2"
    }
}
```
```json Capture
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "payMit": {
            "result": "SUCCESS",
            "order": {
                "status": "CAPTURED"
            }
        },
        "updateSessionTokenMitData": null,
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=SESSION0002702761970I5748593L78&result=CAPTURED&post_date=2025-05-22T09:12:43.721Z&tran_id=23229588-d063-4ca9-a2ff-2e15dc67d2e5&ref=0196f7441ff974f4f388834e813f729e&track_id=0196f7441ff72e0c64f9eae0bd33824dv2&auth=&order_id=0196f7441ff72e0c64f9eae0bd33824c&requested_order_id=202210101255255144669&refund_order_id=0196f7441ff72e0c64f9eae0bd33824c&payment_type=card&invoice_id=19121922&transaction_date=2025-05-22 12:05:16&receipt_id=0196f7441ff72e0c64f9eae0bd33824c&trn_udf=User define data"
        }
    }
}
```
```json Void
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "payMit": {
            "result": "SUCCESS",
            "order": {
                "status": "VOID"
            }
        },
        "updateSessionTokenMitData": null,
        "transactionData": {
            "redirect_url": "https://upayments.com/en/?payment_id=SESSION0002033808953M3881454J77&result=CANCELLED&post_date=2025-05-22T09:17:23.131Z&tran_id=4e31f9e8-77e4-4f4c-b416-93a27dd8f314&ref=0196f748640a8fa2ae7658e1e792a38f&track_id=0196f7486409db863b83f7e9e7b4b5c6v2&auth=&order_id=0196f7486409db863b83f7e9e7b4b5c5&requested_order_id=202210101255255144669&refund_order_id=0196f7486409db863b83f7e9e7b4b5c5&payment_type=card&invoice_id=19121923&transaction_date=2025-05-22 12:05:18&receipt_id=0196f7486409db863b83f7e9e7b4b5c5&trn_udf=User define data"
        }
    }
}
```

<br />

# How you will get in Webhook?

## Authorize

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/1a6c282e4e9d610b62762cf4540cab37417093e51f4f3ef60a8038c0f4d2ce80-Authorize.png",
        "",
        ""
      ],
      "align": "center"
    }
  ]
}
[/block]


## Capture

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/b8c4318b3e32259d186c285104f1c39b05fd855ab4464449af9b110b9cc7013c-capture.png",
        "",
        ""
      ],
      "align": "center"
    }
  ]
}
[/block]


## Void

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/297152678cb92fcbf979a03e553f12faeaeb97241b4df86c68dbc1bd1a0b5209-void.png",
        "",
        ""
      ],
      "align": "center"
    }
  ]
}
[/block]