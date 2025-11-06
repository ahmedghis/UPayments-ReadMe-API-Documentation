---
title: Retrieve cards
excerpt: Retrieve customer cards from token
api:
  file: upayment-api-documentation-6.json
  operationId: retrieveCustomerCards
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

This API lets you retrieve the Cards details saved by the customers. Details can be listed as per the merchant's design in your own browser.  

![](https://files.readme.io/db2820d71eddfa9a8e2fecfc9ccfa12bf858c0883d22d3043ea0fffc4e585eec-image.png)

<br />

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request Model

The request is a POST request with the following parameters: 

| Input Parameter     | Type               | Length      | Description                                                                                                                                                                                                          |
| :------------------ | :----------------- | :---------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| customerUniqueToken | integer, mandatory | 8 (minimum) | Pass customer unique token here. This unique token will retrieved all saved card. You will get **customerUniqueToken** from [Create Token](https://developers.upayments.com/reference/createcustomeruniquetoken) API |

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

![](https://files.readme.io/03c2ac8-image.png)
