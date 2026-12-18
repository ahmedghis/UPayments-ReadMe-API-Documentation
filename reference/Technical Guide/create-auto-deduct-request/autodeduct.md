---
api:
  file: upayments-api.json
  operationId: AutoDeduct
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

<Callout icon="📘" theme="info">
  ### Before you use Auto Deduct

  * **Activation required:** Auto Deduct must be enabled for your merchant account from the UPayments admin portal by your UPayments Account Manager. Otherwise the API returns: `"Auto deduct is disabled for your account, Kindly contact support."`
  * **Saved credit cards only:** Auto Deduct charges cards saved with UPayments (Visa, Mastercard). KNET and KFAST cards can't be auto-deducted.
  * **No multi-merchant split:** Auto Deduct payments can't be split between sub-merchants.
</Callout>

## Request Model

The request is a POST request with the following parameters:

<Table align={["left","left","left","left"]}>
  <thead>
    <tr>
      <th style={{ textAlign: "left" }}>
        Input Parameter
      </th>

      <th style={{ textAlign: "left" }}>
        Type
      </th>

      <th style={{ textAlign: "left" }}>
        Length
      </th>

      <th style={{ textAlign: "left" }}>
        Description
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ textAlign: "left" }}>
        order
      </td>

      <td style={{ textAlign: "left" }}>
        object, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      </td>

      <td style={{ textAlign: "left" }}>

      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        order.id
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        50
      </td>

      <td style={{ textAlign: "left" }}>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        order.reference
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        255
      </td>

      <td style={{ textAlign: "left" }}>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        order.description
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        500
      </td>

      <td style={{ textAlign: "left" }}>
        Refers to the order description
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        order.currency
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        3
      </td>

      <td style={{ textAlign: "left" }}>
        Pass your currency code here. You will get the[ Currency Code](https://developers.upayments.com/reference/multi-currency) from here.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        order.amount
      </td>

      <td style={{ textAlign: "left" }}>
        float, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        22
      </td>

      <td style={{ textAlign: "left" }}>
        The amount you are seeking to charge the customer. Accepts decimal values, e.g. 2.500.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        language
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        2
      </td>

      <td style={{ textAlign: "left" }}>
        * _en_* to display the checkout page in English
        * _ar_* to display the checkout page in Arabic
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        reference
      </td>

      <td style={{ textAlign: "left" }}>
        object, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      </td>

      <td style={{ textAlign: "left" }}>

      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        reference.id
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        35
      </td>

      <td style={{ textAlign: "left" }}>
        Refers to the order or transaction ID in your own system we will save your ID for our reference.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        customer
      </td>

      <td style={{ textAlign: "left" }}>
        object, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      </td>

      <td style={{ textAlign: "left" }}>

      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        customer.name
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        50
      </td>

      <td style={{ textAlign: "left" }}>
        Pass customer name for our reference
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        customer.email
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        50
      </td>

      <td style={{ textAlign: "left" }}>
        Pass customer email address here.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        customer.mobile
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>
        15
      </td>

      <td style={{ textAlign: "left" }}>
        Pass customer mobile number here.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        customer.uniqueToken
      </td>

      <td style={{ textAlign: "left" }}>
        integer, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      8–18
      </td>

      <td style={{ textAlign: "left" }}>
        Pass customer unique token here. you will get [saved cards](https://developers.upayments.com/reference/retrievecustomercards) on payment page.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        card
      </td>

      <td style={{ textAlign: "left" }}>
        object, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      </td>

      <td style={{ textAlign: "left" }}>

      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        card.token
      </td>

      <td style={{ textAlign: "left" }}>
        string, mandatory
      </td>

      <td style={{ textAlign: "left" }}>

      </td>

      <td style={{ textAlign: "left" }}>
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
        "uniqueToken": "94771608",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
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

## Error when Auto Deduct is not enabled

```json
{
    "status": false,
    "message": "Auto deduct is disabled for your account, Kindly contact support.",
    "data": []
}
```
