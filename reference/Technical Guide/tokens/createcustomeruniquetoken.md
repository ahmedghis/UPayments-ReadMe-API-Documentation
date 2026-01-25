---
title: Create Customer Unique Token
excerpt: Users can create customer unique token for saving Credit/Debit cards
api:
  file: sandbox-api-base-url.json
  operationId: createcustomeruniquetoken
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Request Model

The request is a POST request with the following parameters: 	

| Input Parameter     | Type               | Length                      | Description                              |
| :------------------ | :----------------- | :-------------------------- | :--------------------------------------- |
| customerUniqueToken | integer, mandatory | 8 (minimum) to 18 (maximum) | Pass the customer's unique token here -  |

```json Create Token Request
{
    "customerUniqueToken":9904917379121
}
```

<br />

## Response Model

Customer unique token created successfully

```json
{
  "status": true,
  "message": "Customer unique token created successfully",
  "data": {
    "customerUniqueToken": 9904917379121
  }
}
```

> ❗️ customerUniqueToken Formation
>
> The customerUniqueToken is used as the primary identifier to retrieve a customer’s saved credit cards. To protect sensitive financial data, you must ensure this token is non-predictable.
>
> **Format:** Must be a numeric string between 8 and 18 digits.
>
> **Strict Requirement: **Do not use a standalone phone number. Phone numbers are public-facing and easily guessable, which creates a high security risk.
>
> **Implementation Strategy: **We strongly recommend concatenating your internal System User ID with the customer's phone number.
>
> **Objective: ** This composite approach ensures the token is unique to your system and impossible for unauthorized parties to guess or enumerate.
