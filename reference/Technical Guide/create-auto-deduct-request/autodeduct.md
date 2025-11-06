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
        order
      </td>

      <td>
        array, mandatory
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
        string, mandatory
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
        Pass your currency code here. You will get the[ Currency Code](https://developers.upayments.com/reference/multi-currency) from here.
      </td>
    </tr>

    <tr>
      <td>
        order.amount
      </td>

      <td>
        string, mandatory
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
        reference
      </td>

      <td>
        array, mandatory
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
        array, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        customer.name
      </td>

      <td>
        string, mandatory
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
        string, mandatory
      </td>

      <td>
        50
      </td>

      <td>
        Pass customer email address here.
      </td>
    </tr>

    <tr>
      <td>
        customer.mobile
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        15
      </td>

      <td>
        Pass customer mobile number here.
      </td>
    </tr>

    <tr>
      <td>
        customer.uniqueToken
      </td>

      <td>
        integer, mandatory
      </td>

      <td>

      </td>

      <td>
        Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.
      </td>
    </tr>

    <tr>
      <td>
        card
      </td>

      <td>
        array, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        card.token
      </td>

      <td>
        string, mandatory
      </td>

      <td>

      </td>

      <td>
        Pass the card token here. You will get the card token from [Retrieve cards](https://developers.upayments.com/reference/retrievecustomercards)
      </td>
    </tr>
  </tbody>
</Table>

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
