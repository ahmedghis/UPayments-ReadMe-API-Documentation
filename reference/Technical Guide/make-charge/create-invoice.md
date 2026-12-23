---
title: Create Invoice
excerpt: Create UPay invoices from an external platform
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

## Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

Using the [charge request](https://developers.upayments.com/reference/addcharge) API, you can create UPay invoices from your application (which could include an ERP, e-commerce, or any other external platform) and send them as a payment link to your end customers and cardholders.

Required input parameters in  [charge request](https://developers.upayments.com/reference/addcharge)

* `paymentGateway.src`= create-invoice
* `notificationType` = all/email/sms/link (mandatory)

> 📘 Note:
>
> The `invoice_id` received in the response can be passed with [get-payment-status](https://developers.upayments.com/reference/checkpaymentstatus) API to fetch the transaction details of the respective invoice

* Create Invoice feature does not work when the `extraMerchantData` parameter is used and has any value
* `notificationType` is mandatory while using this feature

> 🚧 Note
>
> Emails, WhatsApp messages, and SMS will be sent only on the Production environment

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
        array of objects, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        products.name
      </td>

      <td>
        string, optional
      </td>

      <td>

      255
      </td>

      <td>
        Product name, shown on the checkout page and receipt.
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
        Product description, shown on the checkout page.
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

      6
      </td>

      <td>
        Unit price of the product, in `order.currency`.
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

      18
      </td>

      <td>
        Number of units of the product.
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
        50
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
        ISO 4217 currency code, e.g. `KWD`. See [Multi-Currency](https://developers.upayments.com/reference/multi-currency) for supported currencies.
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
        The amount to charge. Between 0.001 and 1,000,000. For other currencies, the 0.001 KWD minimum applies after conversion to KWD. KWD amounts accept up to 3 decimal places, e.g. 2.500.
      </td>
    </tr>

    <tr>
      <td>
        paymentGateway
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
        **paymentGateway.src**
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        14 (maximum)
      </td>

      <td>
        Set to `create-invoice`.
      </td>
    </tr>

    <tr>
      <td>
        **notificationType**
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        5 (maximum)
      </td>

      <td>
        • **email** - send the invoice link by email only. You should provide the customer.email.  
        • **sms** - send the invoice link by SMS only. You should provide the customer.mobile.  
        • **link** - returns only the invoice URL through the response.  
        • **all**- send the invoice link by both email and SMS, you have to provide all the needed parameters.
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
        EN to display the checkout page in English  
        AR to display the checkout page in Arabic
      </td>
    </tr>

    <tr>
      <td>
        isSaveCard
      </td>

      <td>
        boolean, optional
      </td>

      <td>
        1
      </td>

      <td>
        Set to `true` to let the customer save the card on the invoice payment page. Use together with `tokens.customerUniqueToken`.
      </td>
    </tr>

    <tr>
      <td>
        tokens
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
        tokens.creditCard
      </td>

      <td>
        string, optional
      </td>

      <td>
        25
      </td>

      <td>
        Pass the credit card token.
      </td>
    </tr>

    <tr>
      <td>
        tokens.customerUniqueToken
      </td>

      <td>
        integer, optional
      </td>

      <td>
        8–18
      </td>

      <td>
        Send this to show the customer their saved cards and let them save a new card. Integer of 8 to 18 digits; use **exactly 8 digits** if you want to use [KFAST](https://developers.upayments.com/reference/kfast-save-card). Create it first with [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).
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
        35
      </td>

      <td>
        Your own ID for this request, for example your order number. UPayments stores it and returns it as `reference` in Get Payment Status, so you can match the result to your order.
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
        50
      </td>

      <td>
        Your ID for the customer. Stored with the transaction and shown in the UPayments dashboard.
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
        Customer full name. Stored with the transaction and shown in the UPayments dashboard.
      </td>
    </tr>

    <tr>
      <td>
        customer.email
      </td>

      <td>
        string, optional (required when notificationType is email or all)
      </td>

      <td>
        50
      </td>

      <td>
        Customer email address. If **notificationType = email** customer will receive the payment receipt on this email address.
      </td>
    </tr>

    <tr>
      <td>
        customer.mobile
      </td>

      <td>
        string, optional (required when notificationType is sms or all)
      </td>

      <td>
        15
      </td>

      <td>
        Customer mobile number, including the country code prefixed with + and digits only (e.g. +96512345678). If **notificationType = sms** or **all**, the customer will receive the payment SMS on this mobile number.
      </td>
    </tr>

    <tr>
      <td>
        returnUrl
      </td>

      <td>
        string,mandatory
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
        notificationUrl
      </td>

      <td>
        string,mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The notification URL will receive the webhook data
      </td>
    </tr>

    <tr>
      <td>
        plugin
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
        plugin.src
      </td>

      <td>
        string, optional
      </td>

      <td>
        11
      </td>

      <td>
        Supported plugin opencart,whmcs,cscart,opencart,woocommerce,magento,ecwid
      </td>
    </tr>
  </tbody>
</Table>

## Request Model

```json email
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard ",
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
        "src": "create-invoice"
    },
   "notificationType": "email",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "922337203685475580",
        "name": "Jhon Smith",
        "email": "jhon.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://developers.upayments.com/",
    "notificationUrl": "https://webhook.site/92eb6888-362b-4874-840f-3fff620f7cf4"
}
```
```json sms
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10.00,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10.00,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20.00
    },
    "paymentGateway": {
        "src": "create-invoice"
    },
   "notificationType": "sms",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216",
    "customerExtraData": "User define data"
}
```
```json link
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10.00,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10.00,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20.00
    },
    "paymentGateway": {
        "src": "create-invoice"
    },
   "notificationType": "link",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216",
    "customerExtraData": "User define data"
}
```
```json all
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10.00,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10.00,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20.00
    },
    "paymentGateway": {
        "src": "create-invoice"
    },
   "notificationType": "all",
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/2547b895-5899-4a21-a6f2-ed34c4228216",
    "customerExtraData": "User define data"
}
```

## Response Model

```json email
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "sms": false,
        "email": true,
        "link": false,
        "url": null,
        "invoice_id": "GLpNw0yk9K"
    }
}
```
```json sms
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "sms": true,
        "email": false,
        "link": false,
        "url": null,
        "invoice_id": "n8P1kry6Lx"
    }
}
```
```json link
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "sms": false,
        "email": false,
        "link": true,
        "url": "https://sandbox-uinvoice.upayments.com/68n4paAmZn",
        "invoice_id": "68n4paAmZn"
    }
}
```
```json all
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "sms": true,
        "email": false,
        "link": false,
        "url": null,
        "invoice_id": "n8P1kry6Lx"
    }
}
```
