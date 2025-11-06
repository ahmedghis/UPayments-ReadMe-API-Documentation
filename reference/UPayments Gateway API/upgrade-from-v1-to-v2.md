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

- **API Upgrades**
  - Sandbox Testing Environment
    - Testing Your Upgrades
  - Production Environment
    - Go-Live Checklist
- **Plugin Upgrades **

# API Upgrades

## Sandbox Testing Environment

We highly recommend starting with the UInterfaceV2 Testing Environment to test the upgraded Payment Gateway and its features before switching to the Production Environment

Follow the following steps to upgrade your current UInterfaceV1 to the latest UInterface V2 Sandbox Testing Environment.

1. Update your code with reference to the sample code provided [here](https://developers.upayments.com/reference/addcharge) in order to [create a payment request](https://developers.upayments.com/reference/addcharge).
2. Update your payment request API endpoint from  
    <https://api.upayments.com/test-payment> to  
   <https://sandboxapi.upayments.com/api/v1/>
3. Test Authorization Token (API Key) : **`jtest123 `**(same as in v1)  
   Token for Authorization Header (White Labeled API Key): **`e66a94d579cf75fba327ff716ad68c53aae11528`**

The old APIs endpoints must be replaced with new new API endpoints given below

[block:parameters]
{
  "data": {
    "h-0": "",
    "h-1": "UInterface V1 Test/Production Environment",
    "h-2": "UInterface V2 Test Environment",
    "0-0": "Create Payment request",
    "0-1": "Test: <https://api.upayments.com/test-payment>  \nProd: <https://api.upayments.com/payment-request>",
    "0-2": "<https://sandboxapi.upayments.com/api/v1/charge>",
    "1-0": "Create Customer Unique Token (To save cards)",
    "1-1": "<https://api.upayments.com/api/merchant/token>",
    "1-2": "<https://sandboxapi.upayments.com/api/v1/create-customer-unique-token>",
    "2-0": "Add cards",
    "2-1": "Live: <https://api.upayments.com/api/merchant/token>",
    "2-2": "\\<<https://sandboxapi.upayments.com/api/v1/add-card>>",
    "3-0": "Retrieve Token",
    "3-1": "<https://api.upayments.com/api/merchant/user/cards>",
    "3-2": "<https://sandboxapi.upayments.com/api/v1/retrieve-customer-cards>",
    "4-0": "Check Payment Status",
    "4-1": "<https://statusapi.upayments.com/api/check/payment/status>",
    "4-2": "<https://sandboxapi.upayments.com/api/v1/get-payment-status/{track_id}>",
    "5-0": "Check payment Button Status for whitelabeled users",
    "5-1": "<https://statusapi.upayments.com/api/check/button/status>",
    "5-2": "<https://sandboxapi.upayments.com/api/v1/check-payment-button-status>",
    "6-0": "Create Refunds",
    "6-1": "Live only: <https://api.upayments.com/create-refund>",
    "6-2": "<https://sandboxapi.upayments.com/api/v1/create-refund>",
    "7-0": "Delete single vendor refund",
    "7-1": "Live only<https://api.upayments.com/delete-refund>",
    "7-2": "<https://sandboxapi.upayments.com/api/v1/delete-refund>",
    "8-0": "Create multi-vendor refunds",
    "8-1": "Live only<https://api.upayments.com/create-multivendor-refund>",
    "8-2": "<https://sandboxapi.upayments.com/api/v1/create-multivendor-refund>",
    "9-0": "Delete multi-vendor refund",
    "9-1": "-",
    "9-2": "<https://sandboxapi.upayments.com/api/v1/delete-multivendor-refund>"
  },
  "cols": 3,
  "rows": 10,
  "align": [
    "left",
    "left",
    "left"
  ]
}
[/block]


### Testing your Upgrades

After replacing all V1 APIs with UInterfaceV2 APIs, you can start [Testing](https://developers.upayments.com/reference/test-environment-details) using the Sandbox Environment.

This Environment facilitates testing the upgrade without requiring real payments or charges. This environment has the same behavior as the Production Environment, including the creation of genuine objects.

Test API Keys can be used for this purpose, along with [Test Card](https://developers.upayments.com/reference/test-cards) details.

## Production Environment

The below APIs will need to be replaced with new V2 API Production Environment Links 

|                                                    | UInterface V1 Production Environment                       | UInterface V2 Production Environment                              |
| :------------------------------------------------- | :--------------------------------------------------------- | :---------------------------------------------------------------- |
| Create Payment request                             | <https://api.upayments.com/payment-request>                | <https://uapi.upayments.com/api/v1/charge>                        |
| Create Customer Unique Token (To save cards)       | <https://api.upayments.com/api/merchant/token>             | <https://uapi.upayments.com/api/v1/create-customer-unique-token>  |
| Add cards                                          | <https://api.upayments.com/api/merchant/token>             | <https://uapi.upayments.com/api/v1/add-card>                      |
| Retrieve Token                                     | <https://api.upayments.com/api/merchant/user/cards>        | <https://uapi.upayments.com/api/v1/retrieve-customer-cards>       |
| Check Payment Status                               | <https://statusapi.upayments.com/api/check/payment/status> | <https://uapi.upayments.com/api/v1/get-payment-status/{track_id}> |
| Check payment Button Status for whitelabeled users | <https://statusapi.upayments.com/api/check/button/status>  | <https://uapi.upayments.com/api/v1/check-payment-button-status>   |
| Create Refunds                                     | <https://api.upayments.com/create-refund>                  | <https://uapi.upayments.com/api/v1/create-refund>                 |
| Delete single vendor refund                        | <https://api.upayments.com/delete-refund>                  | <https://uapi.upayments.com/api/v1/delete-refund>                 |
| Create multi-vendor refunds                        | <https://api.upayments.com/create-multivendor-refund>      | <https://uapi.upayments.com/api/v1/create-multivendor-refund>     |
| Delete multi-vendor refund                         | -                                                          | <https://uapi.upayments.com/api/v1/delete-multivendor-refund>     |

## Go-Live Checklist

Once you finalize your upgrade by testing V2 Sandbox Environment and updating to V2 Production APIs, you are ready for the final Go-Live Checklist to ensure that everything is working smoothly:

- [x] **Update Endpoints**  
  Update V2 Sandbox Environment's endpoints to V2 Production Environment
  - V2 Production Environment API: <https://uapi.upayments.com/>
  - Example: Replace <https://sandboxapi.upayments.com/api/v1/charge> with <https://uapi.upayments.com/api/v1/charge>
- [x] **Production API Keys (Bearer Token)**  
  These keys will be the same as V1 API Production Keys
- [x] Check out the [Go-live Checklist](https://developers.upayments.com/reference/go-live-checklist) for more details

# Plugins

If you are using a UInterfaceV1 plugin, please find the new UInterfaceV2 plugin list below:

- [Woocommerce](https://developers.upayments.com/reference/woocommerce)
- [Magento](https://developers.upayments.com/reference/magento)
- [OpenCart](https://developers.upayments.com/reference/opencart)
- [CS Cart](https://developers.upayments.com/reference/cs-cart)

<br />

If you have any questions or in need of any assistance, kindly contact our team at: [api.support@upayments.com](mailto:api.support@upayments.com)