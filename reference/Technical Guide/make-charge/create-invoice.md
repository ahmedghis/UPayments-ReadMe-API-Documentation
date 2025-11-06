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
Using the [charge request](https://developers.upayments.com/reference/addcharge) API, you can create UPay invoices from your application (which could include an ERP, e-commerce, or any other external platform) and send them as a payment link to your end customers and cardholders.

Required input parameters in  [charge request](https://developers.upayments.com/reference/addcharge)

- `paymentGateway.src`= create-invoice
- `notificationType` = all/email/sms/link (mandatory)

> 📘 Note:
> 
> The `invoice_id` received in the response can be passed with [get-payment-status](https://developers.upayments.com/reference/checkpaymentstatus) API to fetch the transaction details of the respective invoice

- Create Invoice feature does not work when the ExtraMerchantsData parameter is used and has any value
- `notificationType` is mandatory while using this feature

> 🚧 Note
> 
> Emails, WhatsApp messages, and SMS will be sent only on the Production environment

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
    "1-2": "",
    "1-3": "Pass product name here",
    "2-0": "products.description",
    "2-1": "string, optional",
    "2-2": "",
    "2-3": "Pass product description here",
    "3-0": "products.price",
    "3-1": "float, optional",
    "3-2": "",
    "3-3": "Pass product price here",
    "4-0": "products.quantity",
    "4-1": "integer, optional",
    "4-2": "",
    "4-3": "Pass quantity here",
    "5-0": "order",
    "5-1": "object, mandatory",
    "5-2": "",
    "5-3": "",
    "6-0": "order.id",
    "6-1": "string, mandatory",
    "6-2": "50",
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
    "9-3": "Pass order currency here",
    "10-0": "order.amount",
    "10-1": "float, mandatory",
    "10-2": "22",
    "10-3": "The amount you are seeking to charge the customer accepts decimal values e.g. 2.50.",
    "11-0": "paymentGateway",
    "11-1": "object, mandatory",
    "11-2": "",
    "11-3": "",
    "12-0": "**paymentGateway.src**",
    "12-1": "string, mandatory",
    "12-2": "11 (maximum)",
    "12-3": "You need to pass payment source here like ** create-invoice** ",
    "13-0": "**notificationType**",
    "13-1": "string, mandatory",
    "13-2": "5 (maximum)",
    "13-3": "• **email** - send the invoice link by email only. You should provide the customer.email.  \n• **sms** - send the invoice link by SMS only. You should provide the customer.mobile.  \n• **link** - returns only the invoice URL through the response.  \n• **all **- send the invoice link by both email and SMS, you have to provide all the needed parameters.",
    "14-0": "language",
    "14-1": "string, mandatory",
    "14-2": "2",
    "14-3": "EN to display the checkout page in English  \nAR to display the checkout page in Arabic",
    "15-0": "isSaveCard",
    "15-1": "boolean, mandatory",
    "15-2": "1",
    "15-3": "\"true\" or \"false\" to indicate if the customer wants to save the card or not",
    "16-0": "tokens",
    "16-1": "object, mandatory",
    "16-2": "",
    "16-3": "",
    "17-0": "tokens.creditCard",
    "17-1": "string, optional",
    "17-2": "25",
    "17-3": "Pass the credit card token.",
    "18-0": "tokens.customerUniqueToken",
    "18-1": "integer, optional",
    "18-2": "8 (minimum)",
    "18-3": "Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.",
    "19-0": "reference",
    "19-1": "object",
    "19-2": "",
    "19-3": "",
    "20-0": "reference.id",
    "20-1": "string, mandatory",
    "20-2": "150",
    "20-3": "Refers to the order or transaction ID in your own system we will save your ID for our reference.",
    "21-0": "customer",
    "21-1": "object, mandatory",
    "21-2": "",
    "21-3": "",
    "22-0": "customer.uniqueId",
    "22-1": "string, mandatory",
    "22-2": "150",
    "22-3": "Pass customer unique ID for our reference",
    "23-0": "customer.name",
    "23-1": "string, mandatory",
    "23-2": "50",
    "23-3": "Pass customer name for our reference",
    "24-0": "customer.email",
    "24-1": "string, mandatory",
    "24-2": "50",
    "24-3": "Pass customer email address here. If **notificationType = email** customer will receive the payment receipt on this email address.",
    "25-0": "customer.mobile",
    "25-1": "number, mandatory",
    "25-2": "10",
    "25-3": "Pass customer phone number here. If **notificationType = mobile** customer will receive the payment sms on this mobile number.",
    "26-0": "returnUrl",
    "26-1": "string,mandatory",
    "26-2": "250",
    "26-3": "The return URL you like to have the successful payment",
    "27-0": "cancelUrl",
    "27-1": "string, mandatory",
    "27-2": "250",
    "27-3": "The cancel URL you like to have the cancel or failure payment",
    "28-0": "notificationUrl",
    "28-1": "string,mandatory",
    "28-2": "250",
    "28-3": "The notification URL will receive the webhook data",
    "29-0": "plugin",
    "29-1": "object, optional",
    "29-2": "",
    "29-3": "",
    "30-0": "plugin.src",
    "30-1": "string, optional",
    "30-2": "11",
    "30-3": "Supported plugin opencart,whmcs,cscart,opencart,woocommerce,magento,ecwid"
  },
  "cols": 4,
  "rows": 31,
  "align": [
    "left",
    "left",
    "left",
    "left"
  ]
}
[/block]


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
        "uniqueId": "2129879kjbljg767881",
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
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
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
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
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
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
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
        "url": "https://dev-uinvoice.upayments.com/68n4paAmZn",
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