---
title: Authorize
api:
  file: sandbox-api-base-urlV2.2.json
  operationId: post_authorize
deprecated: false
hidden: false
link:
  new_tab: false
metadata:
  robots: index
---
## Request Model

The request is a POST request with the following parameters:

| Input Parameter     | Type               | Length                      | Description                           |
| :------------------ | :----------------- | :-------------------------- | :------------------------------------ |
| customerUniqueToken | integer, mandatory | 8 (minimum) to 18 (maximum) | Pass the customer's unique token here |

```json Create Token Request
{
    "customerUniqueToken":9904917379121
}
```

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
