---
title: Create token
excerpt: Users can create customer unique token for saving Credit/Debit cards
api:
  file: upayment-api-documentation-6.json
  operationId: createCustomerUniqueToken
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

Overview Description

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.

## Request Model

The request is a POST request with the following parameters:

| Input Parameter     | Type               | Length                    | Description                                                                    |
| :------------------ | :----------------- | :------------------------ | :----------------------------------------------------------------------------- |
| customerUniqueToken | integer, mandatory | 8 (minimum), 18 (maximum) | Pass customer unique token here. This unique token is attached with save card. |

```json Create Token Request
{
    "customerUniqueToken":88662682872
}
```

## Response Model

```json Create Token Response
{
    "status": true,
    "message": "Customer unique token created successfully",
    "data": {
        "customerUniqueToken": 88662682872
    }
}
```
