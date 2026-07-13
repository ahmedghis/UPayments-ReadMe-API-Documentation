---
api:
  file: upayment-api-documentation-6.json
  operationId: addCard
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Overview

To save a user's card details, you should include a unique numeric value in the "**[customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)**" variable when sending a request. If the user has not opted to save their card, this field should be left empty. The value you choose should be unique, such as the user's mobile number.

Users will be able to see their saved cards within the system and select them for future transactions. If there are no saved cards for the requested customer with the current merchant, the system will save the details for future transactions. By following this process, you can ensure that user card details are stored securely and easily accessible for future transactions.

<Callout icon="📘" theme="info">
  ### Request Header

  Add "Authorization": "Bearer {Token}" to the request header.
</Callout>

## Request Model

The request is a POST request with the following parameters:

| Input Parameter                                                                   | Type               | Length      | Description                                                                                                                                                                      |
| :-------------------------------------------------------------------------------- | :----------------- | :---------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| returnUrl                                                                         | string, mandatory  | 255         | Pass the redirect URL here                                                                                                                                                       |
| [customerUniqueToken](https://uint.readme.io/reference/createcustomeruniquetoken) | integer, mandatory | 8 (minimum) | This card will attach to this customer token. You will get **customerUniqueToken** from [Create Token](https://developers.upayments.com/reference/createcustomeruniquetoken) API |

```json Add Card Request
{
    "returnUrl":"https://upayments.com/en/",
    "customerUniqueToken": 8866268287
}
```

## Response Model

```json Add Card Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "link": "https://sandboxapi.upayments.com/my-cards?session_id=259728N7127B05l673679224g05202250803k5w5b50Yn8"
    }
}

```

<br />
