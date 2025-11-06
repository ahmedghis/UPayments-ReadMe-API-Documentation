---
title: KFAST Save Card (KNET Integration)
excerpt: ''
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# KFAST Save Card (KNET Integration)

**KFAST** is an integration powered by the **KNET Payment Gateway** that allows customers to save their card details for future purchases—eliminating the need to re-enter information at checkout.

This feature enables a **faster, more convenient, and secure** payment experience for returning customers.

> 📘 **Note**
> 
> Cards saved via KFAST are securely managed by **KNET**, not UPayments.

***

## 🔑 Key Benefits of KFAST

- **Faster Checkout**  
  Returning customers can complete transactions without re-entering card details.

- **Enhanced Security**  
  Card information is stored and handled exclusively on KNET’s secure infrastructure.

- **Wide Acceptance**  
  KFAST is supported by a large number of merchants across **Kuwait**, both online and offline.

***

## 🛠️ How to Enable KFAST

Follow these simple steps to implement the KFAST Save Card feature in your integration:

1. **Create a customer token**  
   Use the [Create Customer Unique Token](https://developers.upayments.com/reference/createcustomeruniquetoken) endpoint.

2. **Pass the token during checkout**  
   Provide the `customeruniquetoken` in the [Add Charge](https://developers.upayments.com/reference/addcharge) API request.

KNET will handle the secure storage of card data. You can later **fetch saved card details** using the same `customeruniquetoken`.

> ✅ **Works with both Whitelabel and Non-Whitelabel integrations**

> 🚧 **Important**
> 
> The **KFAST feature is not available in sandbox mode**. Testing must be done in a live environment.

***

![KFAST Flow 1](https://files.readme.io/dd4e00528f1cad4d5233d8d1a2614991d3e467afdce0d6b87abf6a90ad60766c-image.png)

![KFAST Flow 2](https://files.readme.io/a42f7f588f98e22b1d71b0854e79d1b46d8791997ca61d3d5c841f91d7f6d166-image.png)