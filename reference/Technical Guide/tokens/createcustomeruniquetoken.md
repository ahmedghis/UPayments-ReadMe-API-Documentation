---
api:
  file: upayments-api.json
  operationId: createcustomeruniquetoken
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

## Request Model

The request is a POST request with the following parameters:

| Input Parameter     | Type               | Length                      | Description                           |
| :------------------ | :----------------- | :-------------------------- | :------------------------------------ |
| customerUniqueToken | integer, mandatory | 8 (minimum) to 18 (maximum) | The token you choose for this customer, digits only. It must be unique; an existing token returns `422`. |

> ❗️ customerUniqueToken Formation
>
> The customerUniqueToken is used as the primary identifier to retrieve a customer’s saved credit cards. To protect sensitive financial data, you must ensure this token is non-predictable.
>
> **Format:** An integer of 8 to 18 digits (sending it as an integer is recommended). To use KFAST for saving KNET cards, it must be **exactly 8 digits**.
>
> **Strict Requirement:** Do not use a standalone phone number. Phone numbers are public-facing and easily guessable, which creates a high security risk.
>
> **Implementation Strategy:** We strongly recommend concatenating your internal System User ID with the customer's phone number.
>
> **Objective:** This composite approach ensures the token is unique to your system and impossible for unauthorized parties to guess or enumerate.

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
