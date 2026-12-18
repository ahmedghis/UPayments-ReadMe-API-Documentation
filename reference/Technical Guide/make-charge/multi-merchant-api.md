---
title: 'Multi-merchant Payment'
excerpt: >-
  Merchants who manage multiple sub-merchants can streamline payments using
  UPay’s charge API and passing Multi-merchant parameter. This feature allows a
  single payment request to handle payments across multiple sub-merchants.
deprecated: false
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

<Callout icon="📘" theme="info">
  ### Test API Keys (Bearer Token)

  * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API: **NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL**

  (or)

  * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T**

  Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

  ### Secret Key (HMAC)

  For generating the HMAC Signature, use the Secret Key (HMAC) as explained <Anchor target="_blank" href="https://developers.upayments.com/reference/hmac-authentication">here </Anchor>

  **Secret Key:&#x20;**&#x73;k_test_01a0a4b450b4c4738b586d7f33134d44
</Callout>

## Steps to Enable Multi-merchant API

1. **Using the Multi-merchant API**<br />To activate the multi-merchant functionality, include an array called `extraMerchantData` within your [payment request](https://developers.upayments.com/reference/addcharge). This array allows you to provide specific information for each sub-merchant involved in the transaction.

2. **Manage Payments for Sub-merchants**<br />With the `extraMerchantData` array, you can define details for multiple sub-merchants, making it easy to organize and distribute payments efficiently within a single transaction. You can define fees for multiple sub-merchants within the array for each transaction.

3. **Set Up Your UPay Account**<br />Ensure you have a UPay account with complete and verified information in the “My Account” section. This information is essential for verification, and once verified, you can facilitate deposits through this account.

This setup provides an efficient way to manage transactions for multiple sub-merchants, saving time and simplifying reconciliation. If you need additional assistance with setting up the Multi-merchant API, our support team is here to help!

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
        extraMerchantData.amount
      </td>

      <td>
        float, mandatory
      </td>

      <td>
        10
      </td>

      <td>
        Pass the merchant transaction amount.
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetCharge
      </td>

      <td>
        float, mandatory
      </td>

      <td>
        2,2
      </td>

      <td>
        **Main merchant Knet charge rate** for the sub-merchant. This is the merchant's (main merchant) commission for each transaction from the sub-merchant. This amount is credited to the main merchant
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.knetChargeType
      </td>

      <td>
        string,  mandatory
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
        float, mandatory
      </td>

      <td>
        2,2
      </td>

      <td>
        **Main Merchant Credit Card Charge Rate** for the Sub-Merchant.  This is the merchant's (main merchant) commission for each transaction from the sub-merchant. (Includes MasterCard, Visa, Samsung Pay, Google Pay, and Apple Pay). This amount is credited to the main merchant
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ccChargeType
      </td>

      <td>
        string,  mandatory
      </td>

      <td>
        10
      </td>

      <td>
        CC charge type (**fixed** or **percentage**)
      </td>
    </tr>

    <tr>
      <td>
        extraMerchantData.ibanNumber
      </td>

      <td>
        string, array, mandatory
      </td>

      <td>
        30
      </td>

      <td>
        Sub-merchant IBAN Numbers. Defines which sub-merchant bank account to deposit the Order amount after commissions are deducted.
      </td>
    </tr>

    <tr>
      <td>
        subMerchantIban
      </td>

      <td>
        string, Optional
      </td>

      <td>
        50
      </td>

      <td>
        Pass the IBAN of the Sub-Merchant if you want their logo and name to be displayed in the payment link instead of the Main-Merchant details.
      </td>
    </tr>

    <tr>
      <td>
        enabledPaymentMethods
      </td>

      <td>
        object, Optional
      </td>

      <td>

      </td>

      <td>
        By including the enabledPaymentMethods object in your Multi-Merchant API request, you can define exactly which options the end customer sees.

        "enabledPaymentMethods": \{<br />"knet": true,<br />"credit_card": true,<br />"samsung_pay": false,<br />"apple_pay": false,<br />"apple_pay_knet": false,<br />"google_pay": false<br />\},<br />**Note:** This feature is currently available for the non-whitelabel payment links. If this parameter is not passed, the system will continue to use the default UPayments dashboard configurations.
      </td>
    </tr>
  </tbody>
</Table>

## Request Model

```json Show Main-Merchant Details in Payment Link
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "922337203685475580",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336",
    "customerExtraData": "User define data",
    "extraMerchantData": [
      {
        "amount": 10,
        "knetCharge": 5,
        "knetChargeType": "fixed",
        "ccCharge": 10,
        "ccChargeType": "percentage",
        "ibanNumber": "KW91KFHO1122334455611223344556"
      },
      {
        "amount": 10,
        "knetCharge": 5,
        "knetChargeType": "fixed",
        "ccCharge": 7,
        "ccChargeType": "percentage",
        "ibanNumber": "KW31NBOK6677889910111213141516"
      }
 ]
}
```
```json Show Sub-Merchant Details in Payment link
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard",
            "price": 10,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 10,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech K380 Keyboard",
        "currency": "KWD",
        "amount": 20
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "John Smith",
        "email": "john.smith@upayments.com",
        "mobile": "+96512345678"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336",
    "customerExtraData": "User define data",
	  "subMerchantIban":"KW91KFHO1122334455611223344556",
    "extraMerchantData": [
          {
            "amount": 20,
            "knetCharge": 5,
            "knetChargeType": "fixed",
            "ccCharge": 10,
            "ccChargeType": "percentage",
            "ibanNumber": "KW91KFHO1122334455611223344556"
          }
	]
}
```
```json Show Enabled Payment Methods per Sub-merchant or Request
{
    "products": [
        {
            "name": "Logitech K380",
            "description": "Logitech K380 / Easy-Switch for Upto 3 Devices, Slim Bluetooth Tablet Keyboard ",
            "price": 500,
            "quantity": 1
        },
        {
            "name": "Logitech M171 Wireless Optical Mouse",
            "description": "Logitech M171 Wireless Optical Mouse  (2.4GHz Wireless, Blue Grey)",
            "price": 500,
            "quantity": 1
        }
    ],
    "order": {
        "id": "202210101255255144669",
        "reference": "11111991",
        "description": "Purchase order received for Logitech",
        "currency": "KWD",
        "amount": 1200
    },
    "language": "en",
    "reference": {
        "id": "202210101202210101"
    },
    "customer": {
        "uniqueId": "2129879kjbljg767881",
        "name": "Dharmendra Kakde",
        "email": "kakde.dharmendra@upayments.com",
        "mobile": "+96566336537"
    },
    "customerExtraData": "User define data",
    "extraMerchantData": [
        {
            "amount": 600,
            "ccCharge": 25,
            "ccChargeType": "percentage",
            "knetCharge": 25,
            "knetChargeType": "percentage",
            "ibanNumber": "KW91KFHO1122334455611223344556"
        },
        {
            "amount": 600,
            "ccCharge": 25,
            "ccChargeType": "percentage",
            "knetCharge": 25,
            "knetChargeType": "percentage",
            "ibanNumber": "KW31NBOK6677889910111213141516"
        }
    ],
    "enabledPaymentMethods": {
        "knet": true,
        "credit_card": true,
        "samsung_pay": false,
        "apple_pay": false,
        "apple_pay_knet": false,
        "google_pay": false
    },
    "paymentGateway": {
        "src": "cc"
    },
    "returnUrl": "https://upayments.com/en/",
    "cancelUrl": "https://error.com",
    "notificationUrl": "https://webhook.site/d7c6e1c8-b98b-4f77-8b51-b487540df336"
}
```

## Response Model

```json 201 - Success
{
    "status": true,
    "message": "Data received successfully",
    "data": {
        "link": "https://sandbox.upayments.com?session_id=20230944381710911035600999484952060712837211701"
    }
}
```
```json 422 Error - Amounts do not match
{
    "message": "Sum of Order amount and Extra Merchant Data total amount are not matched",
    "errors": {
        "orderAmount": [
            "Sum of Order amount and Extra Merchant Data total amount are not matched"
        ]
    }
}
```

***

<br />

## Explanation

```json Example (fragment of the request body)
"extraMerchantData": [
        {
            "amount": 100,
            "knetCharge": 0.900,
            "knetChargeType": "percentage",
            "ccCharge": 10,
            "ccChargeType": "percentage",
            "ibanNumber": "Sub-merchant-A"
        },
        {
            "amount": 120,
            "knetCharge": 10,
            "knetChargeType": "percentage",
            "ccCharge": 15,
            "ccChargeType": "percentage",
            "ibanNumber": "Sub-merchant-B"
        },
        {
            "amount": 30,
            "knetCharge": 0.750,
            "knetChargeType": "fixed",
            "ccCharge": 18,
            "ccChargeType": "percentage",
            "ibanNumber": "Sub-merchant-C"
        }
    ]
```

### For Sub-merchant-A

- If a cardholder pays through KNET, Sub-merchant-A gets 99.100 KWD, and 0.900 KWD will go to the main merchant (API owner).
- If a cardholder pays via MasterCard/Visa/Apple Pay/Samsung Pay/Google Pay, Sub-merchant-A will get 90 KWD (90%), and 10% will go to the main merchant, which is the owner of the API.

### For Sub-merchant-B

- If a cardholder pays through KNET, Sub-merchant-B gets 108 KWD, and 12 KWD (10%) will go to the main merchant (API owner).
- If a cardholder pays via MasterCard/Visa/Apple Pay/Samsung Pay/Google Pay, Sub-merchant-B will get 102 KWD (85%), and 18 KWD (15%) will go to the main merchant, which is the owner of the API.

### For Sub-merchant-C

- If a cardholder pays through KNET, Sub-merchant-C gets 29.250 KWD, and 0.750 KWD will go to the main merchant (API owner).
- If a cardholder pays via MasterCard/Visa/Apple Pay/Samsung Pay/Google Pay, Sub-merchant-C will get 24.6 KWD (82%), and 5.4KWD (18%) will go to the main merchant, which is the owner of the API.

<Callout icon="⚠️" theme="warn">
  ### Not Supported Payment Method

  Multi-merchant requests using `extraMerchantData` do not support `create-invoice` as a valid value for `paymentGateway.src`
</Callout>

### Multi-merchant compatibility

| Feature | Supported with multi-merchant split? |
| :--- | :--- |
| Saved cards (`tokens.customerUniqueToken`) | Yes. The payer is one person, so they can save and use their cards. |
| Authorization (hold and capture) | Yes, at capture: send `extraMerchantData` in [`POST /authorize/{order_id}/capture`](https://developers.upayments.com/reference/capture). |
| Invoices (`create-invoice`) | No |
| Auto Deduct | No. Auto Deduct payments can't be split between sub-merchants. |

<Callout icon="📘" theme="info">
  ### Sub-Merchant Commission Limits

  Sub-merchant commission cannot be set to zero. The total commission is calculated using the following formula:

  Total Sub-Merchant Commission = UPayments Commission + Main Merchant Commission<br />While you can set the Main Merchant Commission to 0, the UPayments Commission must remain active. Setting the total commission to zero will cause UPayments processing fees to be deducted directly from the main merchant's account balance, resulting in a negative balance.

  To prevent balance deficits, the sub-merchant commission must always cover at least the base UPayments processing rate.
</Callout>
