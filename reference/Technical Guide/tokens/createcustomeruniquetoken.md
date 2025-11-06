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

The request is a POST request with the following parameters: &#x9;

| Input Parameter     | Type               | Length                      | Description                           |
| :------------------ | :----------------- | :-------------------------- | :------------------------------------ |
| customerUniqueToken | integer, mandatory | 8 (minimum) to 18 (maximum) | Pass the customer's unique token here |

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

> 📘 Try it now by editing the Body Params section
>
> Change values and click "Try It!" in the editor
