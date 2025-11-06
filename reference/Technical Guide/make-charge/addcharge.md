---
title: Make charge
excerpt: It will return payment link
api:
  file: upayment-api-documentation-6.json
  operationId: addCharge
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Overview

Overview

> 📘 Request Header
> 
> Add "Authorization": "Bearer {Token}" to the request header.

## Request Model

The request is a POST request with the following parameters:

[block:parameters]
{
  "data": {
    "h-0": "Input Parameter",
    "h-1": "Type",
    "h-2": "Length",
    "h-3": "Description",
    "0-0": "products",
    "0-1": "object, optional",
    "0-2": "",
    "0-3": "",
    "1-0": "products. name",
    "1-1": "string, optional",
    "1-2": "255",
    "1-3": "Pass product name here",
    "2-0": "products.description",
    "2-1": "string, optional",
    "2-2": "255",
    "2-3": "Pass product description here",
    "3-0": "products.price",
    "3-1": "float, optional",
    "3-2": "7",
    "3-3": "Pass product price here",
    "4-0": "products.quantity",
    "4-1": "integer, optional",
    "4-2": "7",
    "4-3": "Pass quantity here",
    "5-0": "order",
    "5-1": "object, mandatory",
    "5-2": "",
    "5-3": "",
    "6-0": "order.id",
    "6-1": "string, mandatory",
    "6-2": "40",
    "6-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "7-0": "order.reference",
    "7-1": "string, optional",
    "7-2": "255",
    "7-3": "Refers to the order or transaction ID in your system that you have sent in the request earlier",
    "8-0": "order.description",
    "8-1": "string, mandatory",
    "8-2": "500",
    "8-3": "Refers to the order description",
    "9-0": "order.currency",
    "9-1": "string, mandatory",
    "9-2": "3",
    "9-3": "",
    "10-0": "order.amount",
    "10-1": "float, mandatory",
    "10-2": "22",
    "10-3": "The amount you are seeking to charge the customer accepts decimal values e.g. 2.50.",
    "11-0": "paymentGateway",
    "11-1": "object, (Mandatory if you are **White label user**)",
    "11-2": "",
    "11-3": "",
    "12-0": "paymentGateway.src",
    "12-1": "string, (Mandatory if you are **White label user**)",
    "12-2": "11 (maximum)",
    "12-3": "You need to pass payment source here like **knet, cc, samsung-pay, apple-pay, apple-pay-knet, google-pay and create-invoice** ",
    "13-0": "[notificationType (for create-invoice)](https://developers.upayments.com/reference/create-invoice)",
    "13-1": "string, (Mandatory if using the above **paymentGateway.src =  create-invoice**)",
    "13-2": "5 (maximum)",
    "13-3": "• email - send the invoice link by email only. You should provide the customer.email.  \n• sms - send the invoice link by SMS only. You should provide the customer.mobile.  \n• link - returns only the invoice URL through the response.  \n• all - send the invoice link by both email and SMS, you have to provide all the needed parameters.",
    "14-0": "language",
    "14-1": "string, mandatory",
    "14-2": "2",
    "14-3": "**en** to display the checkout page in English  \n**ar** to display the checkout page in Arabic",
    "15-0": "[tokens](https://developers.upayments.com/reference/createcustomeruniquetoken)",
    "15-1": "object, mandatory",
    "15-2": "",
    "15-3": "",
    "16-0": "[tokens.customerUniqueToken](https://developers.upayments.com/reference/createcustomeruniquetoken)",
    "16-1": "integer, optional",
    "16-2": "8 (minimum)",
    "16-3": "Pass customer unique token here. you will get [saved card](https://developers.upayments.com/reference/createtokenfromcard) on payment page.",
    "17-0": "reference",
    "17-1": "object, mandatory",
    "17-2": "",
    "17-3": "",
    "18-0": "reference.id",
    "18-1": "string, mandatory",
    "18-2": "150",
    "18-3": "Refers to the order or transaction ID in your own system we will save your ID for our reference.",
    "19-0": "customer",
    "19-1": "object, optional",
    "19-2": "",
    "19-3": "",
    "20-0": "customer.uniqueId",
    "20-1": "string, optional",
    "20-2": "150",
    "20-3": "Pass customer unique ID for our reference",
    "21-0": "customer.name",
    "21-1": "string, optional",
    "21-2": "50",
    "21-3": "Pass customer name for our reference",
    "22-0": "customer.email",
    "22-1": "string, optional",
    "22-2": "50",
    "22-3": "Pass customer email address here. If **notificationType  = email**  customer will receive the payment receipt on this email address.",
    "23-0": "customer.mobile",
    "23-1": "string, optional",
    "23-2": "15",
    "23-3": "Pass customer phone number here. If **notificationType.mobile** is **true** customer will receive the payment sms on this mobile number.",
    "24-0": "customerExtraData",
    "24-1": "string, optional",
    "24-2": "",
    "24-3": "We can pass any User Define Data (UDF) here",
    "25-0": "[extraMerchantData](https://developers.upayments.com/reference/multi-vendor-api)",
    "25-1": "object, optional",
    "25-2": "",
    "25-3": "",
    "26-0": "extraMerchantData.amount",
    "26-1": "float, optional",
    "26-2": "10",
    "26-3": "Pass merchant transaction amount.",
    "27-0": "extraMerchantData.knetCharge",
    "27-1": "float, optional",
    "27-2": "2,2",
    "27-3": "**Main vendor Knet charge rate** for the sub vendor. This is the merchant's (main vendor) commission for each transaction from the sub-vendor. This amount is credited to the main vendor",
    "28-0": "extraMerchantData.knetChargeType",
    "28-1": "string, optional",
    "28-2": "10",
    "28-3": "Knet charge type (**fixed** or **percentage**)",
    "29-0": "extraMerchantData.ccCharge",
    "29-1": "float, optional",
    "29-2": "2,2",
    "29-3": "**Main vendor Credit Card charge rate** for the sub-vendor.  This is the merchants' (main vendor) commission for each transaction from the sub-vendor. (Includes MasterCard, Visa, Samsung Pay, Google Pay, and Apple Pay). This amount is credited to the main vendor",
    "30-0": "extraMerchantData.ccChargeType",
    "30-1": "string, optional",
    "30-2": "10",
    "30-3": "CreditCard charge type (**fixed** or **percentage**)",
    "31-0": "extraMerchantData.ibanNumber",
    "31-1": "string, optional",
    "31-2": "25",
    "31-3": "Sub-vendor IBAN Numbers. Defines which Sub vendor Bank account to deposit the Order amount after commisions are deducted.",
    "32-0": "returnUrl",
    "32-1": "string, mandatory",
    "32-2": "250",
    "32-3": "The return URL you like to have the successful payment, example:  \n`https://upayments.com/en/?payment_id=100527020000000598&result=CAPTURED&post_date=0927\n&tran_id=527020000293353&ref=527020000040&track_id=019988a5066a999800a57eb83d309bafv2\n&auth=B54978&order_id=019988a5066a999800a57eb83d309bae&requested_order_id=202210101255255144669\n&refund_order_id=019988a5066a999800a57eb83d309bae&payment_type=knet&invoice_id=6058253\n&transaction_date=2025-09-27%2003%3A09%3A49&receipt_id=019988a5066a999800a57eb83d309bae&trn_udf=User%20define%20data`",
    "33-0": "cancelUrl",
    "33-1": "string, mandatory",
    "33-2": "250",
    "33-3": "The cancel URL you like to have the cancel or failure payment",
    "34-0": "[notificationUrl](https://developers.upayments.com/reference/webhook)",
    "34-1": "string, mandatory",
    "34-2": "250",
    "34-3": "The notification URL will receive the [webhook ](https://developers.upayments.com/reference/webhook)data",
    "35-0": "plugin",
    "35-1": "object, optional",
    "35-2": "",
    "35-3": "",
    "36-0": "plugin.src",
    "36-1": "string, optional",
    "36-2": "11",
    "36-3": "Supported plugin opencart,whmcs,cscart,woocommerce,magento,ecwid,android-sdk,ios-sdk and flutter-sdk",
    "37-0": "paymentLinkExpiryInMinutes",
    "37-1": "integer, optional",
    "37-2": "",
    "37-3": "If you want to set the expiration for the payment link, you need to set this parameter value in minutes."
  },
  "cols": 4,
  "rows": 38,
  "align": [
    "left",
    "left",
    "left",
    "left"
  ]
}
[/block]


***

## Explore Different Charge Types

1. [Whitelabel](https://developers.upayments.com/reference/whitelabel)
2. [Non-Whitelabel](https://developers.upayments.com/reference/non-whitelabel)
3. [With Retrieving Saved Cards](https://developers.upayments.com/reference/retrieve-saved-cards)
4. [Multi-merchant](https://developers.upayments.com/reference/multi-vendor-api)
5. [Create Invoice](https://developers.upayments.com/reference/create-invoice)