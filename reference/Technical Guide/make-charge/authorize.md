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
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request Model

The request is a POST request with the following parameters:

<Table align={["left","left","left","left"]}>
  <thead>
    <tr>
      <th>
        Input Parameter
      </th>

      <th>
        Type
      </th>

      <th>
        Length
      </th>

      <th>
        Description
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        products
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        products. name
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass product name here
      </td>
    </tr>

    <tr>
      <td>
        products.description
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass product description here
      </td>
    </tr>

    <tr>
      <td>
        products.price
      </td>

      <td>
        float, optional
      </td>

      <td>
        7
      </td>

      <td>
        Pass product price here
      </td>
    </tr>

    <tr>
      <td>
        products.quantity
      </td>

      <td>
        integer, optional
      </td>

      <td>
        7
      </td>

      <td>
        Pass quantity here
      </td>
    </tr>

    <tr>
      <td>
        order
      </td>

      <td>
        object, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        order.id
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        40
      </td>

      <td>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td>
        order.reference
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td>
        order.description
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        500
      </td>

      <td>
        Refers to the order description
      </td>
    </tr>

    <tr>
      <td>
        order.currency
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        3
      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        order.amount
      </td>

      <td>
        float, mandatory
      </td>

      <td>
        22
      </td>

      <td>
        The amount you are seeking to charge the customer accepts decimal values e.g. 2.50.
      </td>
    </tr>

    <tr>
      <td>
        paymentGateway
      </td>

      <td>
        object, (Mandatory if you are **White label user**)
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        paymentGateway.src
      </td>

      <td>
        string, (Mandatory if you are **White label user**)
      </td>

      <td>
        11 (maximum)
      </td>

      <td>
        You need to pass payment source here like **cc,** 
      </td>
    </tr>

    <tr>
      <td>
        operationType
      </td>

      <td>
        string, optional
      </td>

      <td>

      </td>

      <td>
        You need to pass payment source here like **authorize, capture, and void**
      </td>
    </tr>

    <tr>
      <td>
        authorizeId
      </td>

      <td>
        string, optional
      </td>

      <td>

      </td>

      <td>
        You have to pass the **order\_id** which you received in the webhook.\
        **Note: Once you authorize the transaction after that you have to pass the authorizeId**
      </td>
    </tr>

    <tr>
      <td>
        language
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        2
      </td>

      <td>
        * \*en\*\* to display the checkout page in English  
        * \*ar\*\* to display the checkout page in Arabic
      </td>
    </tr>

    <tr>
      <td>
        [tokens](https://developers.upayments.com/reference/createcustomeruniquetoken)
      </td>

      <td>
        object, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        [tokens.customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)
      </td>

      <td>
        integer, optional
      </td>

      <td>
        8 (minimum)
      </td>

      <td>
        Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.
      </td>
    </tr>

    <tr>
      <td>
        reference
      </td>

      <td>
        object, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        reference.id
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        150
      </td>

      <td>
        Refers to the order or transaction ID in your own system we will save your ID for our reference.
      </td>
    </tr>

    <tr>
      <td>
        customer
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        customer.uniqueId
      </td>

      <td>
        string, optional
      </td>

      <td>
        150
      </td>

      <td>
        Pass customer unique ID for our reference
      </td>
    </tr>

    <tr>
      <td>
        customer.name
      </td>

      <td>
        string, optional
      </td>

      <td>
        50
      </td>

      <td>
        Pass customer name for our reference
      </td>
    </tr>

    <tr>
      <td>
        customer.email
      </td>

      <td>
        string, optional
      </td>

      <td>
        50
      </td>

      <td>
        Pass customer email address here. If **notificationType  = email**  customer will receive the payment receipt on this email address.
      </td>
    </tr>

    <tr>
      <td>
        customer.mobile
      </td>

      <td>
        string, optional
      </td>

      <td>
        15
      </td>

      <td>
        Pass customer phone number here. If **notificationType.mobile** is **true** customer will receive the payment sms on this mobile number.
      </td>
    </tr>

    <tr>
      <td>
        customerExtraData
      </td>

      <td>
        string, optional
      </td>

      <td>

      </td>

      <td>
        We can pass any User Define Data (UDF) here
      </td>
    </tr>

    <tr>
      <td>
        [extraMerchantData](https://developers.upayments.com/reference/multi-vendor-api)
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.amount
      </td>

      <td>
        float, optional
      </td>

      <td>
        10
      </td>

      <td>
        Pass merchant transaction amount.
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetCharge
      </td>

      <td>
        float, optional
      </td>

      <td>
        2,2
      </td>

      <td>
        * \*Main vendor Knet charge rate\*\* for the sub vendor. This is the merchant's (main vendor) commission for each transaction from the sub-vendor. This amount is credited to the main vendor
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetChargeType
      </td>

      <td>
        string, optional
      </td>

      <td>
        10
      </td>

      <td>
        Knet charge type (**fixed** or **percentage**)
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ccCharge
      </td>

      <td>
        float, optional
      </td>

      <td>
        2,2
      </td>

      <td>
        * \*Main vendor Credit Card charge rate\*\* for the sub-vendor.  This is the merchants' (main vendor) commission for each transaction from the sub-vendor. (Includes MasterCard, Visa, Samsung Pay, Google Pay, and Apple Pay). This amount is credited to the main vendor
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ccChargeType
      </td>

      <td>
        string, optional
      </td>

      <td>
        10
      </td>

      <td>
        CreditCard charge type (**fixed** or **percentage**)
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ibanNumber
      </td>

      <td>
        string, optional
      </td>

      <td>
        25
      </td>

      <td>
        Sub-vendor IBAN Numbers. Defines which Sub vendor Bank account to deposit the Order amount after commisions are deducted.
      </td>
    </tr>

    <tr>
      <td>
        returnUrl
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The return URL you like to have the successful payment
      </td>
    </tr>

    <tr>
      <td>
        cancelUrl
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The cancel URL you like to have the cancel or failure payment
      </td>
    </tr>

    <tr>
      <td>
        [notificationUrl](https://developers.upayments.com/reference/webhook)
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The notification URL will receive the [webhook ](https://developers.upayments.com/reference/webhook)data
      </td>
    </tr>
  </tbody>
</Table>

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

<Image align="center" src="https://files.readme.io/1a6c282e4e9d610b62762cf4540cab37417093e51f4f3ef60a8038c0f4d2ce80-Authorize.png" />

## Capture

<Image align="center" src="https://files.readme.io/b8c4318b3e32259d186c285104f1c39b05fd855ab4464449af9b110b9cc7013c-capture.png" />

## Void

<Image align="center" src="https://files.readme.io/297152678cb92fcbf979a03e553f12faeaeb97241b4df86c68dbc1bd1a0b5209-void.png" />
