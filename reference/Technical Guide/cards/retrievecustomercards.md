---
api:
  file: upayments-api.json
  operationId: retrievecustomercards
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

This API allows you to retrieve the Card details saved by customers. You can list the details according to the merchant's design in your browser.

![UPayments payment page offering a saved card ending in 8726](https://files.readme.io/db2820d71eddfa9a8e2fecfc9ccfa12bf858c0883d22d3043ea0fffc4e585eec-image.png)

## Request Model

The request is a POST request with the following parameters:

| Input Parameter     | Type               | Length      | Description                                                                                                                                                                                                            |
| :------------------ | :----------------- | :---------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| customerUniqueToken | integer, mandatory | 8–18        | The customer unique token the cards were saved under. All cards saved under this token are returned. You will get **customerUniqueToken** from [Create Token](https://developers.upayments.com/reference/createcustomeruniquetoken) API |

```json Retrieve Cards Request
{
    "customerUniqueToken":8866268287
}
```

## Response Model

```json Retrieve Cards Response (Single Card)
{
    "status": true,
    "message": "Card received successfully",
    "data": {
        "customerCards": [
            {
                "brand": "MASTERCARD",
                "number": "512345xxxxxx0008",
                "scheme": "MASTERCARD",
                "token": "9735417547051929"
            }
        ]
    }
}
```
```json Retrieve Cards Response (Multiple Card)
{
    "status": true,
    "message": "Card received successfully",
    "data": {
        "customerCards": [
            {
                "brand": "MASTERCARD",
                "number": "512345xxxxxx0008",
                "scheme": "MASTERCARD",
                "token": "9707735648585576"
            },
            {
                "brand": "MASTERCARD",
                "number": "512345xxxxxx2513",
                "scheme": "MASTERCARD",
                "token": "9851918838414013"
            }
        ]
    }
}
```

**Flow of Add Card and Retrieve card**

![Diagram of the save card and retrieve cards flow between the merchant website, UInterface and the MPGS portal](https://files.readme.io/03c2ac8-image.png)
