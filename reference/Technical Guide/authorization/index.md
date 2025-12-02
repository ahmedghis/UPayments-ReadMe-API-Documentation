---
title: Authorization
excerpt: >-
  This document provides technical specifications for the new transaction
  management APIs: /authorize, /charge (for capture), and /void. These APIs
  support a two-step payment process, allowing merchants to reserve funds first
  (Authorization) and then confirm the final amount (Capture) or release the
  reserved funds (Void).
deprecated: false
hidden: true
metadata:
  robots: index
next:
  description: >-
    Below are 3 main APIs needed to complete Authorize, Capture and Void
    workflow:
  pages:
    - slug: authorize
      title: Authorize
      type: endpoint
    - slug: capture
      title: Capture
      type: endpoint
    - slug: void
      title: Void
      type: endpoint
---
## Shared Request Data Models

The following objects are used across one or more API requests.

### Product Model (Used in Authorize API)

| Input Parameter | Type    | Max Length | Description                               |
| :-------------- | :------ | :--------- | :---------------------------------------- |
| name            | String  | 100        | Name of the product or service.           |
| description     | String  | 255        | Detailed description of the product/item. |
| price           | Decimal | -          | Unit price of the product.                |
| quantity        | Integer | -          | Number of units purchased.                |

<br />

<br />

Below are 3 main APIs needed to complete Authorize, Capture and Void workflow:

1. <Anchor label="Authorize API" target="_blank" href="https://developers.upayments.com/reference/authorize">Authorize API</Anchor>
2. <Anchor label="Capture API" target="_blank" href="https://developers.upayments.com/reference/capture">Capture API</Anchor>
3. <Anchor label="Void API" target="_blank" href="https://developers.upayments.com/reference/void">Void API</Anchor>

<br />