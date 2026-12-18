---
api:
  file: upayments-api.json
  operationId: addcard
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
  ### Activation required

  Add Card must be enabled for your merchant account from the UPayments admin portal by your UPayments Account Manager. Otherwise the API returns a validation error asking you to contact customer support.
</Callout>

You can also save a card during a payment by sending `tokens.customerUniqueToken` in the [charge request](https://developers.upayments.com/reference/addcharge#saving-customer-cards).

To save a user's card details, you should include a unique numeric value in the "**[customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)**" variable when sending a request. The value must be unique per customer. Do not use a standalone phone number: combine your internal user ID with the customer's phone number, as described in [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).

Users will be able to see their saved cards within the system and select them for future transactions. If there are no saved cards for the requested customer with the current merchant, the system will save the details for future transactions. By following this process, you can ensure that user card details are stored securely and easily accessible for future transactions.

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
        [customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)
      </td>

      <td>
        integer, mandatory
      </td>

      <td>
        8–18
      </td>

      <td>
        This card will attach to this customer token. You will get **customerUniqueToken** from [Create Token](https://developers.upayments.com/reference/createcustomeruniquetoken) API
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
        URL the customer is redirected to after saving the card
      </td>
    </tr>

    <tr>
      <td>
        language
      </td>

      <td>
        string, optional
      </td>

      <td>
        2
      </td>

      <td>
        - _en_\* to display the checkout page in English
        - _ar_\* to display the checkout page in Arabic
      </td>
    </tr>
  </tbody>
</Table>

```json Add Card Request
{
  "customerUniqueToken":8866268287,
  "language": "en",
  "returnUrl":"https://upayments.com/en/"
}
```

## Response Model

```json Add Card Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "link": "https://sandbox.upayments.com/my-cards?session_id=259728N7127B05l673679224g05202250803k5w5b50Yn8"
    }
}

```