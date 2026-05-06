---
api:
  file: sandbox-api-base-url.json
  operationId: refund
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
> 🚧 CC refunds are done within 2-3 business days.

### Refund Management

#### Cancellation Policy

* **Eligible for Cancellation:** Refunds can only be deleted (cancelled) if the status is Initiated.
* **Non-Cancellable:** Once the status changes to Refunded, the action is final and cannot be reversed.   

#### Funding & Balance

 To successfully process a refund, your UPayments account must have a sufficient Balance. 

* **Insufficient Funds:** If your balance is too low, you must perform a top-up.
* **Top-up Usage:** Funds added via top-up are reserved strictly for refund processing.   
* **Residual Funds:** Any remaining top-up balance will be automatically swept back to your settlement account during the next Deposit Cycle.   

Processing Timelines Once processed, funds are typically credited to the customer within the following windows: 

* K-NET: 1 working day.   
* Cards (MPGS/Cybersource): Up to 10 working days.   

#### Gateway Retention Limits

Refunds can only be requested for transactions within the following historical windows: 

| Payment Method      | Retention Period |
| :------------------ | :--------------- |
| K-NET               | 6 Months         |
| MPGS                | 2 Years          |
| Cybersource (CYBS)	 | 2 Years          |

> 🚧 KNET refunds are done within 4 hours of refund initiation

<Table align={["left","left","left","left"]}>
  <thead>
    <tr>
      <th>
        Input Parameter
      </th>

      <th>
        Type
      </th>

      <th>
        Length
      </th>

      <th>
        Description
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        orderId
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        255
      </td>

      <td>
        Pass **refund order ID**, which is received in[ Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus) API.
      </td>
    </tr>

    <tr>
      <td>
        totalPrice
      </td>

      <td>
        float, mandatory
      </td>

      <td>
        10,2
      </td>

      <td>
        Enter refund amount
      </td>
    </tr>

    <tr>
      <td>
        customerFirstName
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass the customer's first name
      </td>
    </tr>

    <tr>
      <td>
        customerEmail
      </td>

      <td>
        string, optional
      </td>

      <td>
        250
      </td>

      <td>
        Pass the customer's email
      </td>
    </tr>

    <tr>
      <td>
        customerMobileNumber
      </td>

      <td>
        string, optional
      </td>

      <td>
        10
      </td>

      <td>
        Pass the customer's mobile number
      </td>
    </tr>

    <tr>
      <td>
        reference
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass order reference
      </td>
    </tr>

    <tr>
      <td>
        notifyUrl
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass notification URL
      </td>
    </tr>

    <tr>
      <td>
        requireApproval
      </td>

      <td>
        boolean, optional
      </td>

      <td>
        true/false
      </td>

      <td>
        Pass true if the Refund request needs to be approved.
      </td>
    </tr>

    <tr>
      <td>
        refundReason
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Pass the refund reason  
        **Note:** required only when requireApproval is true
      </td>
    </tr>
  </tbody>
</Table>

# Request Model

```json Single Refund Request
{
    "orderId": "mv1GZnrG2l20221010125525514466916867376022022026038648992c2755f2",
    "totalPrice": 10,
    "customerFirstName": "Jhon",
    "customerEmail": "jhon@upayment.com",
    "customerMobileNumber": "+96512345678",
    "reference": "11223344",
    "notifyUrl": "https://upayments.com/en"
}
```

# Response Model

```json Single Refund Response
{
    "status": true,
    "message": "Refund invoice generated successfully",
    "data": {
        "orderId": "k4eJmnNR8pME3OdxVO6m202210101255255144669168674086486939107564899f80070d8HsUDgrRtCbzbuJFTdH9QyMLNkgaFcKMU",
        "refundOrderId": "HsUDgrRtCbzbuJFTdH9QyMLNkgaFcKMU",
        "refundArn": "202311074314067023726014116806"
    }
}
```

## Data flow diagram for refunds

![](https://files.readme.io/d9894b3-image.png)
