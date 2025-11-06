---
title: Create Auto Deduct Request
excerpt: Create an invoice and auto deduct the payment
api:
  file: upayment-api-documentation-6.json
  operationId: AutoDeduct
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

Overview description 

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
    "0-0": "order",
    "0-1": "array, mandatory",
    "0-2": "",
    "0-3": "",
    "1-0": "order.id",
    "1-1": "string, mandatory",
    "1-2": "50",
    "1-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "2-0": "order.reference",
    "2-1": "string, mandatory",
    "2-2": "255",
    "2-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "3-0": "order.description",
    "3-1": "string, mandatory",
    "3-2": "500",
    "3-3": "Refers to the order description",
    "4-0": "order.currency",
    "4-1": "string, mandatory",
    "4-2": "3",
    "4-3": "Pass your currency code here. You will get the[ Currency Code](https://developers.upayments.com/reference/multi-currency) from here.",
    "5-0": "order.amount",
    "5-1": "string, mandatory",
    "5-2": "22",
    "5-3": "The amount you are seeking to charge the customer accepts decimal values e.g. 2.50.",
    "6-0": "language",
    "6-1": "string, mandatory",
    "6-2": "2",
    "6-3": "**en** to display the checkout page in English  \n**ar** to display the checkout page in Arabic",
    "7-0": "reference",
    "7-1": "array, mandatory",
    "7-2": "",
    "7-3": "",
    "8-0": "reference.id",
    "8-1": "string, mandatory",
    "8-2": "150",
    "8-3": "Refers to the order or transaction ID in your own system we will save your ID for our reference.",
    "9-0": "customer",
    "9-1": "array, mandatory",
    "9-2": "",
    "9-3": "",
    "10-0": "customer.name",
    "10-1": "string, mandatory",
    "10-2": "50",
    "10-3": "Pass customer name for our reference",
    "11-0": "customer.email",
    "11-1": "string, mandatory",
    "11-2": "50",
    "11-3": "Pass customer email address here.",
    "12-0": "customer.mobile",
    "12-1": "string, mandatory",
    "12-2": "15",
    "12-3": "Pass customer mobile number here.",
    "13-0": "customer.uniqueToken",
    "13-1": "integer, mandatory",
    "13-2": "",
    "13-3": "Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.",
    "14-0": "card",
    "14-1": "array, mandatory",
    "14-2": "",
    "14-3": "",
    "15-0": "card.token",
    "15-1": "string, mandatory",
    "15-2": "",
    "15-3": "Pass the card token here. You will get the card token from [Retrieve cards](https://developers.upayments.com/reference/retrievecustomercards)"
  },
  "cols": 4,
  "rows": 16,
  "align": [
    "left",
    "left",
    "left",
    "left"
  ]
}
[/block]


```json Request
{
    "order": {
        "id": "20221010125525515728",
        "reference": "202210101",
        "description": "Merchant Order description",
        "currency": "KWD",
        "amount": "50.000"
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "name": "Khalid Hamza",
        "email": "khalid.hamza@upayments.com",
        "mobile": "94771608",
        "uniqueToken": "94771608"
    },
    "card": {
        "token": "9527876950966554"
    }
}
```
```json Response
{
    "status": true,
    "message": "Your payment transaction was successful",
    "data": {
        "trackId": "20231154052601721123315963438",
        "transaction": {
            "invoiceId": 72620,
            "trackId": "20231154052601721123315963438",
            "amount": "50.000",
            "currency": "KWD",
            "sessionId": "SESSION0002843470869L91576269G8",
            "status": "done",
            "reference": "202210101202210101",
            "paymentId": "HzYEZ2n6pMQZU2tWugeZEVPa25Sb7yAM",
            "paymentType": "card",
            "orderId": "20221010125525515728",
            "result": "CAPTURED",
            "transactionDate": "2023-01-26 11:54:11"
        }
    }
}
```