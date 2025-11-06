---
title: Add cards
excerpt: >-
  Users can create the token from a Credit/Debit card for a faster checkout
  process
api:
  file: upayment-api-documentation-6.json
  operationId: createTokenFromCard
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

To save a user's card details, you should include a unique numeric value in the "**customerUniqueToken**" variable when sending a request. If the user has not opted to save their card, this field should be left empty. The value you choose should be unique, such as the user's mobile number. 

Users will be able to see their saved cards within the system and select them for future transactions. If there are no saved cards for the requested customer with the current merchant, the system will save the details for future transactions. By following this process, you can ensure that user card details are stored securely and easily accessible for future transactions.

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request Model

The request is a POST request with the following parameters:

| Input Parameter                                                                   | Type               | Length      | Description                                                                                                                                                                      |
| :-------------------------------------------------------------------------------- | :----------------- | :---------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| card                                                                              | array, mandatory   |             |                                                                                                                                                                                  |
| card.number                                                                       | integer, mandatory | 16          | Represents the 16 digits of the card that will be charged for the transaction                                                                                                    |
| card.expiry                                                                       | array, mandatory   |             |                                                                                                                                                                                  |
| card.expiry.month                                                                 | string,mandatory   | 2           | Card expiry month                                                                                                                                                                |
| card.expiry.year                                                                  | string,mandatory   | 2           | Card expiry year                                                                                                                                                                 |
| card.securityCode                                                                 | string, mandatory  | 4           | Card CVV / CVC                                                                                                                                                                   |
| card.nameOnCard                                                                   | string, mandatory  | 255         | Name on card                                                                                                                                                                     |
| [customerUniqueToken](https://uint.readme.io/reference/createcustomeruniquetoken) | integer, mandatory | 8 (minimum) | This card will attach to this customer token. You will get **customerUniqueToken** from [Create Token](https://developers.upayments.com/reference/createcustomeruniquetoken) API |

```json Create Token From Card Request
{
    "card": {
        "number": "5123450000000008",
        "expiry": {
            "month": "02",
            "year": "39"
        },
        "securityCode": "100",
        "nameOnCard": "Dharmendra Kakde"
    },
    "customerUniqueToken": 8866268287
}
```

## Response Model

```json Create Token From Card Response
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "brand": "MASTERCARD",
        "number": "512345xxxxxx0008",
        "scheme": "MASTERCARD",
        "token": "9000190846803047"
    }
}

```

**Data Flow of Add card and retrieve card**

![](https://files.readme.io/dae3c46-image.png)
