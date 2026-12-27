---
title: Payment Methods Toggle
excerpt: 'Choose which payment methods your customers see, from the UPayments Dashboard.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Payment Methods Toggle

Gain **full control over the payment methods** displayed to your customers by configuring them directly from your UPayments merchant dashboard.

This feature lets you **dynamically manage which payment options are enabled** for each of your services—allowing you to tailor the checkout experience by region, device type, or business logic.

***

## 🎛 Why Use It?

* Show only relevant payment methods based on service, customer, or location  
* Instantly enable or disable payment methods without changing API calls  
* Enhance user experience by offering streamlined, context-appropriate options

***

## 💳 Supported Payment Methods

UInterfaceV2 supports the following digital payment options:

* **KNET** (Kuwait debit cards)  
* **Credit Cards** (Visa, Mastercard, etc.)  
* **Apple Pay**  
* **Google Pay**  
* **Samsung Pay**

***

## ⚙️ How to Configure

To toggle payment methods for your services:

1. Log in to your [UPayments Merchant Dashboard](https://my.upayments.com)
2. Go to **Account** → **Payment Methods**
3. Open the tab of the service you want to change. For API payments, open **Payment Gateway**
4. Switch each payment method on or off, then select **Save Settings**

![UPayments Dashboard: Account, then Payment Methods, then the Payment Gateway tab with a switch for each payment method](https://raw.githubusercontent.com/ahmedghis/UPayments-ReadMe-API-Documentation/v2.0/.github/assets/dashboard-payment-methods.png)

For more detail, see the [configuration guide](https://upayments.freshdesk.com/en/support/solutions/articles/150000198998-payment-methods).

Changes take effect instantly—no code changes required.

***

By managing your available payment methods smartly, you ensure that every customer sees the most relevant and optimized set of options at checkout.
