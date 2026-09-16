---
title: Upgrade to UInterfaceV2
excerpt: >-
  This guide will walk you through the process of upgrading UPayments UInterface
  Payment Gateway from V1 (Legacy) to the latest UInterfaceV2
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
UInterfaceV2 is equipped with major enhancements and features that elevate the Payment Gateway overall and payment processing experience for merchants and customers.

[Click to learn more about the new features](https://developers.upayments.com/reference/uinterface-features)

In this guide, you will find the following:

* **API Upgrades**
  * Sandbox Testing Environment
    * Testing Your Upgrades
  * Production Environment
    * Go-Live Checklist
* **Plugin Upgrades**

# API Upgrades

## Sandbox Testing Environment

We highly recommend starting with the UInterfaceV2 Testing Environment to test the upgraded Payment Gateway and its features before switching to the Production Environment

Follow the following steps to upgrade your current UInterfaceV1 to the latest UInterface V2 Sandbox Testing Environment.

1. Update your code with reference to the sample code provided [here](https://developers.upayments.com/reference/addcharge) in order to [create a payment request](https://developers.upayments.com/reference/addcharge).
2. Update your payment request API endpoint from<br />[https://api.upayments.com/test-payment](https://api.upayments.com/test-payment) to<br />[https://sandboxapi.upayments.com/api/v1/](https://sandboxapi.upayments.com/api/v1/)

<Callout icon="📘" theme="info">
  ### Test API Keys (Bearer Token)

  * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API :  **NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL**

  (or)

  * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T**

  Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

  ### HMAC Secret Key

  For generating the HMAC Signature, use the HMAC Secret Key as explained <Anchor target="_blank" href="https://developers.upayments.com/reference/hmac-authentication">here </Anchor>

  **Secret Key:&#x20;**&#x73;k_test_01a0a4b450b4c4738b586d7f33134d44
</Callout>

The old API endpoints must be replaced with the new API endpoints given below

<Table align={["left","left","left"]}>
  <thead>
    <tr>
      <th>

      </th>

      <th>
        UInterface V1 Test/Production Environment
      </th>

      <th>
        UInterface V2 Test Environment
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        Create Payment request
      </td>

      <td>
        Test: [https://api.upayments.com/test-payment](https://api.upayments.com/test-payment)<br />Prod: [https://api.upayments.com/payment-request](https://api.upayments.com/payment-request)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/charge](https://sandboxapi.upayments.com/api/v1/charge)
      </td>
    </tr>

    <tr>
      <td>
        Create Customer Unique Token (To save cards)
      </td>

      <td>
        [https://api.upayments.com/api/merchant/token](https://api.upayments.com/api/merchant/token)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/create-customer-unique-token](https://sandboxapi.upayments.com/api/v1/create-customer-unique-token)
      </td>
    </tr>

    <tr>
      <td>
        Add cards
      </td>

      <td>
        Live: [https://api.upayments.com/api/merchant/token](https://api.upayments.com/api/merchant/token)
      </td>

      <td>
        \<[https://sandboxapi.upayments.com/api/v1/add-card](https://sandboxapi.upayments.com/api/v1/add-card)>
      </td>
    </tr>

    <tr>
      <td>
        Retrieve Token
      </td>

      <td>
        [https://api.upayments.com/api/merchant/user/cards](https://api.upayments.com/api/merchant/user/cards)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/retrieve-customer-cards](https://sandboxapi.upayments.com/api/v1/retrieve-customer-cards)
      </td>
    </tr>

    <tr>
      <td>
        Check Payment Status
      </td>

      <td>
        [https://statusapi.upayments.com/api/check/payment/status](https://statusapi.upayments.com/api/check/payment/status)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/get-payment-status/\{track_id\}](https://sandboxapi.upayments.com/api/v1/get-payment-status/\{track_id\})
      </td>
    </tr>

    <tr>
      <td>
        Check payment Button Status for whitelabeled users
      </td>

      <td>
        [https://statusapi.upayments.com/api/check/button/status](https://statusapi.upayments.com/api/check/button/status)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/check-payment-button-status](https://sandboxapi.upayments.com/api/v1/check-payment-button-status)
      </td>
    </tr>

    <tr>
      <td>
        Create Refunds
      </td>

      <td>
        Live only: [https://api.upayments.com/create-refund](https://api.upayments.com/create-refund)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/create-refund](https://sandboxapi.upayments.com/api/v1/create-refund)
      </td>
    </tr>

    <tr>
      <td>
        Delete single vendor refund
      </td>

      <td>
        Live only[https://api.upayments.com/delete-refund](https://api.upayments.com/delete-refund)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/delete-refund](https://sandboxapi.upayments.com/api/v1/delete-refund)
      </td>
    </tr>

    <tr>
      <td>
        Create multi-vendor refunds
      </td>

      <td>
        Live only[https://api.upayments.com/create-multivendor-refund](https://api.upayments.com/create-multivendor-refund)
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/create-multivendor-refund](https://sandboxapi.upayments.com/api/v1/create-multivendor-refund)
      </td>
    </tr>

    <tr>
      <td>
        Delete multi-vendor refund
      </td>

      <td>
        *
      </td>

      <td>
        [https://sandboxapi.upayments.com/api/v1/delete-multivendor-refund](https://sandboxapi.upayments.com/api/v1/delete-multivendor-refund)
      </td>
    </tr>
  </tbody>
</Table>

### Testing your Upgrades

After replacing all V1 APIs with UInterfaceV2 APIs, you can start <Anchor target="_blank" href="https://developers.upayments.com/reference/test-environment-details">testing</Anchor> using the Sandbox Environment.

This Environment facilitates testing the upgrade without requiring real payments or charges. This environment has the same behavior as the Production Environment, including the creation of genuine objects.

Test API Keys can be used for this purpose, along with [Test Card](https://developers.upayments.com/reference/test-cards) details.

## Production Environment

The APIs below will need to be replaced with new V2 API Production Environment Links

|                                                    | UInterface V1 Production Environment                                                                                 | UInterface V2 Production Environment                                                                                                   |
| :------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| Create Payment request                             | [https://api.upayments.com/payment-request](https://api.upayments.com/payment-request)                               | [https://uapi.upayments.com/api/v1/charge](https://uapi.upayments.com/api/v1/charge)                                                   |
| Create Customer Unique Token (To save cards)       | [https://api.upayments.com/api/merchant/token](https://api.upayments.com/api/merchant/token)                         | [https://uapi.upayments.com/api/v1/create-customer-unique-token](https://uapi.upayments.com/api/v1/create-customer-unique-token)       |
| Add cards                                          | [https://api.upayments.com/api/merchant/token](https://api.upayments.com/api/merchant/token)                         | [https://uapi.upayments.com/api/v1/add-card](https://uapi.upayments.com/api/v1/add-card)                                               |
| Retrieve Token                                     | [https://api.upayments.com/api/merchant/user/cards](https://api.upayments.com/api/merchant/user/cards)               | [https://uapi.upayments.com/api/v1/retrieve-customer-cards](https://uapi.upayments.com/api/v1/retrieve-customer-cards)                 |
| Check Payment Status                               | [https://statusapi.upayments.com/api/check/payment/status](https://statusapi.upayments.com/api/check/payment/status) | [https://uapi.upayments.com/api/v1/get-payment-status/\{track_id\}](https://uapi.upayments.com/api/v1/get-payment-status/\{track_id\}) |
| Check payment Button Status for whitelabeled users | [https://statusapi.upayments.com/api/check/button/status](https://statusapi.upayments.com/api/check/button/status)   | [https://uapi.upayments.com/api/v1/check-payment-button-status](https://uapi.upayments.com/api/v1/check-payment-button-status)         |
| Create Refunds                                     | [https://api.upayments.com/create-refund](https://api.upayments.com/create-refund)                                   | [https://uapi.upayments.com/api/v1/create-refund](https://uapi.upayments.com/api/v1/create-refund)                                     |
| Delete single vendor refund                        | [https://api.upayments.com/delete-refund](https://api.upayments.com/delete-refund)                                   | [https://uapi.upayments.com/api/v1/delete-refund](https://uapi.upayments.com/api/v1/delete-refund)                                     |
| Create multi-vendor refunds                        | [https://api.upayments.com/create-multivendor-refund](https://api.upayments.com/create-multivendor-refund)           | [https://uapi.upayments.com/api/v1/create-multivendor-refund](https://uapi.upayments.com/api/v1/create-multivendor-refund)             |
| Delete multi-vendor refund                         | \-                                                                                                                   | [https://uapi.upayments.com/api/v1/delete-multivendor-refund](https://uapi.upayments.com/api/v1/delete-multivendor-refund)             |

## Go-Live Checklist

Once you finalize your upgrade by testing the V2 Sandbox Environment and updating to V2 Production APIs, you are ready for the final Go-Live Checklist to ensure that everything is working smoothly:

* [x] **Update Endpoints**<br />Update V2 Sandbox Environment's endpoints to V2 Production Environment
  * V2 Production Environment API: [https://uapi.upayments.com/](https://uapi.upayments.com/)
  * Example: Replace [https://sandboxapi.upayments.com/api/v1/charge](https://sandboxapi.upayments.com/api/v1/charge) with [https://uapi.upayments.com/api/v1/charge](https://uapi.upayments.com/api/v1/charge)
* [x] **Production API Keys (Bearer Token)**<br />These keys will be the same as V1 API Production Keys
* [x] Check out the [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist) for more details

# Plugins

If you are using a UInterfaceV1 plugin, please find the new UInterfaceV2 plugin list below:

* [Woocommerce](https://developers.upayments.com/reference/woocommerce)
* [Magento](https://developers.upayments.com/reference/magento)
* [OpenCart](https://developers.upayments.com/reference/opencart)
* [CS Cart](https://developers.upayments.com/reference/cs-cart)

<br />

If you have any questions or in need of any assistance, kindly contact our team at: [api.support@upayments.com](mailto:api.support@upayments.com)
