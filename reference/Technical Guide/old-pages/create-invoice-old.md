---
title: Create Invoice-old
excerpt: Create UPay invoices from an external platform
deprecated: false
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

Using the [create payment request](https://developers.upayments.com/reference/addcharge) API, you can create UPay invoices from your application (which could include an ERP, ecommerce or any other external platform) and send them as a payment link to your end customers and card holders.

Required input parameters in  [\[create payment request\]\(](https://developers.upayments.com/reference/addcharge)

* `paymentGateway.src`= create-invoice
* `notificationType` = email/sms/link (mandatory)

> 📘 Note:
>
> The `invoice_id` received in the response can be passed with [get-payment-status](https://developers.upayments.com/reference/checkpaymentstatus) API to fetch the transaction details of the respective invoice

* This feature does not work when ExtraMerchantsData has any value
* `notificationType` is mandatory while using this feature

> 🚧 Note
>
> Emails, Whatsapp messages and SMS will be sent only on Production environment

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
        Pass order currency here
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
        11 (maximum)
      </td>

      <td>
        You need to pass payment source here like **create-invoice** 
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
        • **email** - send the invoice link by email only. You should provide the customer.email.\
        • **sms** - send the invoice link by SMS only. You should provide the customer.mobile.\
        • **link** - returns only the invoice URL through the response.\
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
        EN to display the checkout page in English\
        AR to display the checkout page in Arabic
      </td>
    </tr>

    <tr>
      <td>
        isSaveCard
      </td>

      <td>
        boolean, mandatory
      </td>

      <td>
        1
      </td>

      <td>
        "true" or "false" to indicate if the customer wants to save the card or not
      </td>
    </tr>

    <tr>
      <td>
        tokens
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
        object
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
        object, mandatory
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
        string, mandatory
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
        Pass customer email address here. If **notificationType = email** customer will receive the payment receipt on this email address.
      </td>
    </tr>

    <tr>
      <td>
        customer.mobile
      </td>

      <td>
        number, mandatory
      </td>

      <td>
        10
      </td>

      <td>
        Pass customer phone number here. If **notificationType = mobile** customer will receive the payment sms on this mobile number.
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

```json Request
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
```json Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "sms": true,
        "email": true,
        "link": true,
        "url": "https://uinvoice.upayments.com/BLgeyee79D",
     	  "invoice_id": "BLgeyee79D"
    }
}
```
