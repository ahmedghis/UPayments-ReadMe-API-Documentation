---
api:
  file: upayments-api.json
  operationId: addCharge
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Overview

Make Charge (`POST /charge`) creates a payment and returns a payment link in `data.link`. Redirect the customer to it, then confirm the result with the [webhook](https://developers.upayments.com/reference/webhook) or [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus).

> 🚧 Sending the same charge request twice creates two separate charges. If a request times out, no payment link is returned, so create a new charge and use the new link.

## Required Headers

Send these headers with every request. See [HMAC Authentication](https://developers.upayments.com/reference/hmac-authentication) for how to build `X-Signature`.

| Header          | Value                                          |
| :-------------- | :--------------------------------------------- |
| `Authorization` | `Bearer {API Key}`                             |
| `X-Timestamp`   | Unix timestamp in UTC seconds                  |
| `X-Signature`   | Base64-encoded HMAC-SHA256 signature           |
| `Content-Type`  | `application/json`                             |
| `Accept`        | `application/json`                             |

## Saving customer cards

There are two ways to save a customer's card:

1. **During a payment:** send `tokens.customerUniqueToken` in the charge request. The checkout shows the customer's saved cards and lets them save a new card. This also works for [invoices](https://developers.upayments.com/reference/create-invoice) and [authorizations](https://developers.upayments.com/reference/authorize).
2. **Without a payment:** send the customer to the [Add Card](https://developers.upayments.com/reference/addcard) page (`POST /add-card`).

`tokens` and `isSaveCard` are optional, but you need them if you want to offer saved cards. To list a customer's saved cards, use [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards).

## Request Model

The request is a POST request with the following parameters:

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
        products
      </td>

      <td>
        array of objects, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        products.name
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Product name, shown on the checkout page and receipt.
      </td>
    </tr>

    <tr>
      <td>
        products.description
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Product description, shown on the checkout page.
      </td>
    </tr>

    <tr>
      <td>
        products.price
      </td>

      <td>
        float, optional
      </td>

      <td>
        6
      </td>

      <td>
        Unit price of the product, in `order.currency`.
      </td>
    </tr>

    <tr>
      <td>
        products.quantity
      </td>

      <td>
        integer, optional
      </td>

      <td>
        18
      </td>

      <td>
        Number of units of the product.
      </td>
    </tr>

    <tr>
      <td>
        order
      </td>

      <td>
        object, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        order.id
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        50
      </td>

      <td>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td>
        order.reference
      </td>

      <td>
        string, optional
      </td>

      <td>
        255
      </td>

      <td>
        Refers to the order or transaction ID in your system that you have sent in the request earlier
      </td>
    </tr>

    <tr>
      <td>
        order.description
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        500
      </td>

      <td>
        Refers to the order description
      </td>
    </tr>

    <tr>
      <td>
        order.currency
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        3
      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        order.amount
      </td>

      <td>
        float, mandatory
      </td>

      <td>
        22
      </td>

      <td>
        The amount to charge. Between 0.001 and 1,000,000. For other currencies, the 0.001 KWD minimum applies after conversion to KWD. KWD amounts accept up to 3 decimal places, e.g. 2.500.
      </td>
    </tr>

    <tr>
      <td>
        paymentGateway
      </td>

      <td>
        object, mandatory for whitelabel and Create Invoice only
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        paymentGateway.src
      </td>

      <td>
        string, mandatory for whitelabel and Create Invoice only
      </td>

      <td>
        14 (maximum)
      </td>

      <td>
        Payment method to open directly. One of `knet`, `cc`, `samsung-pay`, `apple-pay`, `apple-pay-knet`, `google-pay`, or `create-invoice` for an invoice; no other value is accepted. Amex cards use `cc`. Mandatory for whitelabel; non-whitelabel keys show the hosted page with all enabled methods.
      </td>
    </tr>

    <tr>
      <td>
        notificationType
      </td>

      <td>
        string, (Mandatory if using the above **paymentGateway.src =  create-invoice**) and optional for other payment methods
      </td>

      <td>
        5 (maximum)
      </td>

      <td>
        • email - send the invoice link by email only. You should provide the customer.email.<br />• sms - send the invoice link by SMS only. You should provide the customer.mobile.<br />• link - returns only the invoice URL through the response.<br />• all - send the invoice link by both email and SMS, you have to provide all the needed parameters.
      </td>
    </tr>

    <tr>
      <td>
        language
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        2
      </td>

      <td>
        - _en_\* to display the checkout page in English
        - _ar_\* to display the checkout page in Arabic
      </td>
    </tr>

    <tr>
      <td>
        [tokens](https://developers.upayments.com/reference/createcustomeruniquetoken)
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        [tokens.customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)
      </td>

      <td>
        integer, optional
      </td>

      <td>
        8–18
      </td>

      <td>
        Send this to show the customer their saved cards and let them save a new card. Integer of 8 to 18 digits; use **exactly 8 digits** if you want to use [KFAST](https://developers.upayments.com/reference/kfast-save-card). Create it first with [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken).
      </td>
    </tr>

    <tr>
      <td>
        tokens.creditCard
      </td>

      <td>
        string, optional
      </td>

      <td>
        25
      </td>

      <td>
        Whitelabel only. Pass the saved card token (from [Retrieve Cards](https://developers.upayments.com/reference/retrievecustomercards)) to charge a saved card. Use with `paymentGateway.src` = **cc** and send `tokens.customerUniqueToken` as well. See the [Whitelabel](https://developers.upayments.com/reference/whitelabel) saved-card example.
      </td>
    </tr>

    <tr>
      <td>
        isSaveCard
      </td>

      <td>
        boolean, optional
      </td>

      <td>
        
      </td>

      <td>
        Set to `true` to save the card the customer pays with. Use together with `tokens.customerUniqueToken`.
      </td>
    </tr>

    <tr>
      <td>
        reference
      </td>

      <td>
        object, mandatory
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        reference.id
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        35
      </td>

      <td>
        Your own ID for this request, for example your order number. UPayments stores it and returns it as `reference` in Get Payment Status, so you can match the result to your order.
      </td>
    </tr>

    <tr>
      <td>
        customer
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        customer.uniqueId
      </td>

      <td>
        string, optional
      </td>

      <td>
        50
      </td>

      <td>
        Your ID for the customer. Stored with the transaction and shown in the UPayments dashboard.
      </td>
    </tr>

    <tr>
      <td>
        customer.name
      </td>

      <td>
        string, optional
      </td>

      <td>
        50
      </td>

      <td>
        Customer full name. Stored with the transaction and shown in the UPayments dashboard.
      </td>
    </tr>

    <tr>
      <td>
        customer.email
      </td>

      <td>
        string, optional
      </td>

      <td>
        50
      </td>

      <td>
        Customer email address. When `notificationType` is `email` or `all`, the payment receipt is sent to this address.
      </td>
    </tr>

    <tr>
      <td>
        customer.mobile
      </td>

      <td>
        string, optional
      </td>

      <td>
        15
      </td>

      <td>
        Customer mobile number with the country code, e.g. `+96512345678`. When `notificationType` is `sms` or `all`, the payment link is sent to this number by SMS.
      </td>
    </tr>

    <tr>
      <td>
        customerExtraData
      </td>

      <td>
        string, optional
      </td>

      <td>

      </td>

      <td>
        Free-text user-defined data (UDF). Returned unchanged as `trn_udf` in the webhook and in the `returnUrl` query string.
      </td>
    </tr>

    <tr>
      <td>
        [extraMerchantData](https://developers.upayments.com/reference/multi-merchant-api)
      </td>

      <td>
        array of objects, optional
      </td>

      <td>

      </td>

      <td>
        One object per sub-merchant. The sum of all `extraMerchantData[].amount` values must equal `order.amount`, otherwise the API returns HTTP 422.
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.amount
      </td>

      <td>
        float, mandatory for multi-merchant
      </td>

      <td>
        10
      </td>

      <td>
        Pass merchant transaction amount.
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetCharge
      </td>

      <td>
        float, mandatory for multi-merchant
      </td>

      <td>
        2,2
      </td>

      <td>
        - _Main merchant Knet charge rate_\* for the sub-merchant. This is the merchant's (main merchant) commission for each transaction from the sub-merchant. This amount is credited to the main merchant
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetChargeType
      </td>

      <td>
        string, mandatory for multi-merchant
      </td>

      <td>
        10
      </td>

      <td>
        Knet charge type (**fixed** or **percentage**)
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ccCharge
      </td>

      <td>
        float, mandatory for multi-merchant
      </td>

      <td>
        2,2
      </td>

      <td>
        - _Main merchant Credit Card charge rate_\* for the sub-merchant.  This is the merchants' (main merchant) commission for each transaction from the sub-merchant. (Includes MasterCard, Visa, Samsung Pay, Google Pay, and Apple Pay). This amount is credited to the main merchant
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ccChargeType
      </td>

      <td>
        string, mandatory for multi-merchant
      </td>

      <td>
        10
      </td>

      <td>
        CreditCard charge type (**fixed** or **percentage**)
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ibanNumber
      </td>

      <td>
        string, mandatory for multi-merchant
      </td>

      <td>
        30
      </td>

      <td>
        Sub-merchant IBAN Numbers. Defines which Sub-merchant Bank account to deposit the Order amount after commissions are deducted.
      </td>
    </tr>

    <tr>
      <td>
        returnUrl
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The return URL you like to have the successful payment, example:\\

        ```text
        https://upayments.com/en/?payment_id=100527020000000598&result=CAPTURED&post_date=0927
        &tran_id=527020000293353&ref=527020000040&track_id=019988a5066a999800a57eb83d309bafv2
        &auth=B54978&order_id=019988a5066a999800a57eb83d309bae&requested_order_id=202210101255255144669
        &refund_order_id=019988a5066a999800a57eb83d309bae&payment_type=knet&invoice_id=6058253
        &transaction_date=2025-09-27%2003%3A09%3A49&receipt_id=019988a5066a999800a57eb83d309bae&trn_udf=User%20define%20data
        ```
      </td>
    </tr>

    <tr>
      <td>
        cancelUrl
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The cancel URL you like to have the cancel or failure payment
      </td>
    </tr>

    <tr>
      <td>
        [notificationUrl](https://developers.upayments.com/reference/webhook)
      </td>

      <td>
        string, mandatory
      </td>

      <td>
        250
      </td>

      <td>
        The notification URL will receive the [webhook ](https://developers.upayments.com/reference/webhook)data
      </td>
    </tr>

    <tr>
      <td>
        plugin
      </td>

      <td>
        object, optional
      </td>

      <td>

      </td>

      <td>

      </td>
    </tr>

    <tr>
      <td>
        plugin.src
      </td>

      <td>
        string, optional
      </td>

      <td>
        11
      </td>

      <td>
        Supported values: opencart, cscart, woocommerce, magento, ecwid, android-sdk and ios-sdk
      </td>
    </tr>

    <tr>
      <td>
        paymentLinkExpiryInMinutes
      </td>

      <td>
        integer, optional
      </td>

      <td>

      </td>

      <td>
        The duration (in minutes) before the payment link or session automatically expires.<br />Format: Positive integer greater than 0.<br />Default: 30 minutes.

        Note: For Whitelabel KNET payments, this parameter is ignored and the expiration defaults to 7 minutes.
      </td>
    </tr>
  </tbody>
</Table>

<br />

***

## Explore Different Charge Types

1. [Whitelabel](https://developers.upayments.com/reference/whitelabel)
2. [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel)
3. [With Retrieving Saved Cards](https://developers.upayments.com/reference/retrieve-saved-cards)
4. [Multi-merchant](https://developers.upayments.com/reference/multi-merchant-api)
5. [Create Invoice](https://developers.upayments.com/reference/create-invoice)