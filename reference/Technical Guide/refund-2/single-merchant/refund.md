---
title: Create Refund
excerpt: Single refund from order id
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
> 🚧 KNET refunds are done within 4 hours of refund initiation

> 🚧 CC refunds are done within 2-3 business days.

Refunds can be deleted (cancelled) if they have been initiated and not "refunded".  
Once refunded, the refund request cannot be cancelled

Refunds are possible only if there is sufficient 'Balance' in your UPayments account  
If 'Balance' is insufficient in your UPay account, you can top up your balance to process the refunds successfully  
The top-up amount will be used for refund purposes only, and the remaining amount, if any, will be returned to the account within the next Deposit cycle.  
The refund will automatically reach your customer's account within 1 working day for K-NET transactions and up to 10 working days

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

<Image border={false} src="https://files.readme.io/d9894b3-image.png" />
