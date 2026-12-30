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

  * **Activation required:** Auto Deduct must be enabled for your merchant account by your UPayments Account Manager. Contact them and share your completed SAQ A for PCI compliance. See [Enable Auto Deduction](https://developers.upayments.com/reference/create-auto-deduct-request#enable-auto-deduction). Otherwise the API returns: `"Auto deduct is disabled for your account, Kindly contact support."`
  * **Saved credit cards only:** Auto Deduct charges cards saved with UPayments (Visa, Mastercard). KNET and KFAST cards can't be auto-deducted.
  * **No multi-merchant split:** Auto Deduct payments can't be split between sub-merchants.
  * **Confirm the result:** Auto Deduct doesn't send webhooks. Use the `trackId` from the response to confirm each payment with [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus).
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
        ISO 4217 currency code, e.g. `KWD`. See [Multi-Currency](https://developers.upayments.com/reference/multi-currency) for supported currencies.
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
        The amount to charge. Between 0.001 and 1,000,000. For other currencies, the 0.001 KWD minimum applies after conversion to KWD. KWD amounts accept up to 3 decimal places, e.g. 2.500.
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
        Your own ID for this request, for example your order number. UPayments stores it and returns it as `reference` in Get Payment Status, so you can match the result to your order. In the sandbox, it must be at least 15 characters.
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
        Customer full name. Stored with the transaction and shown in the UPayments dashboard.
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
        Customer email address.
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
        Customer mobile number with the country code, e.g. `+96512345678`.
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
        The customer unique token (8–18 digits) the card was saved under. See [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).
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
        Token of the saved card to charge. Get it from `data.customerCards[].token` in [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards).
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
        "amount": 50.000
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueToken": 94771608,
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
            "amount": 50.000,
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
