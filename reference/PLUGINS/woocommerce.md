---
title: WooCommerce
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
You can integrate UPayments Payment Gateway with your WooCommerce Store to accept payments from customers.  
The UPayments Plugin enables merchants to accept payments via KNET, Cards, Samsung Pay, Apple Pay, and Google Pay.

## Prerequisites

* UPayments account
* WordPress requires at least version 4.0
* WooCommerce requires at least version 2.4
* PHP requires  at least: 5.5

## Installation

### 1- Download Plugin

Download the WooCommerce plugin (zip file) from our [GitHub repository.](https://github.com/upaymentskwt/woocommerce/tree/main)

<Image align="center" width="40% " src="https://files.readme.io/b9e44cb-image.png" />

### 2- Uploading to WordPress Dashboard

1. Navigate to the 'Add New' in the plugins dashboard.
2. Navigate to the 'Upload' area.
3. Select the plugin zip file from your computer.
4. Click 'Install Now'
5. Activate the plugin in the Plugin dashboard.
6. Enable auto-updates to get the latest plugin updates seamlessly.

![](https://files.readme.io/ffee7489d4305cfb40a07b3a5fc1706cfa5f273d597df48f33b54b57a07445f9-image.png)

### OR Using FTP

1. Download the plugin zip file.
2. Extract the zip file to your computer.
3. Upload the directory to the '/wp-content/plugins/' directory.
4. Activate the plugin in the Plugin dashboard.
5. Enable auto-updates to get the latest plugin updates seamlessly.

![](https://files.readme.io/ffee7489d4305cfb40a07b3a5fc1706cfa5f273d597df48f33b54b57a07445f9-image.png)

### 3- Plugin Configuration

* Navigate to Settings under WooCommerce
* Click on "Payments" under Settings, then click the "Manage" button.

![](https://files.readme.io/e324c6390594942d5fca81d1a0496a5001f7309b0e8f72b13c95db9a73448f0b-image.png)

* **"Active" checkbox:** Activate the payment method by enabling it (if inactive)
* **Description:** Fill with the instructions that the customer will see on checkout (Optional)
* **API Key:** Copy the API keys from the UPayments Web Dashboard under Settings > Payment Gateway > API Keys
* **Debug:**  Enable/disable debug mode, which logs the requests and responses of UPayments to the debug.log file located in the wp-content/plugins/UPayments/ directory.
* **Test Mode:** Enable test mode to be able to test the plugin on sandbox environment.
* **Show paid orders as "Completed"?:** If enabled, all paid orders will be marked as completed.
* **Use New Design:** If enabled, the plugin's modern design will be displayed; else if disabled classic design will be displayed
  * **Enable Save Card:** If enabled, Allow customers to save card details **(Tokenization)** - this feature allowed only in the modern design.
* **Enable Multimerchant:** If enabled, Handle Merchant Account & Charges
  * **Multimerchant Account:** Manage IBAN and charges for Main-Merchant.
* Click "Save Changes"

<br />

![](https://files.readme.io/8c33a3b893b11d86f276d5716bf92b908828b25614b5717df8847ec326df3255-image.png)

<br />

***

## WooCommerce Block Checkout Support Overview

UPayments WooCommerce Plugin now fully supports the modern WooCommerce Block Checkout experience introduced in WooCommerce 8.3+.

### The plugin is compatible with both:

* Classic Checkout ([woocommerce_checkout]) WooCommerce Checkout Block (Gutenberg)
* No additional configuration is required.

### How It Works

The plugin automatically detects the active checkout implementation at runtime and loads the appropriate integration layer.

Merchants can switch between Classic Checkout and Block Checkout without changing any UPayments settings.

<br />
