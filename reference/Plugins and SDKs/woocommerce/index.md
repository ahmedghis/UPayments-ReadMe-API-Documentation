---
title: WooCommerce
excerpt: 'Install and configure the UPayments payment plugin for WooCommerce.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
<Callout icon="🚧" theme="warn">
  ### Always use the latest plugin version

  Only the latest versions of the UPayments plugins support HMAC request signing. Older versions are not supported and may stop working at any time, which would stop your transactions. Update to the latest version and turn on automatic updates where your platform allows it.
</Callout>

You can integrate UPayments Payment Gateway with your WooCommerce Store to accept payments from customers.<br />The UPayments Plugin enables merchants to accept payments via KNET, Cards, Samsung Pay, Apple Pay, and Google Pay.

## Prerequisites

- UPayments account
- WordPress requires at least version 4.0
- WooCommerce requires at least version 2.4
- PHP requires  at least: 5.5

## Installation

### 1- Download Plugin

Download the WooCommerce plugin (zip file) from our <Anchor target="_blank" href="https://github.com/upaymentskwt/woocommerce/tree/main">GitHub repository.</Anchor>


<Image alt="GitHub Code menu with the Download ZIP option for the UPayments WooCommerce plugin" src="https://files.readme.io/b9e44cb-image.png" align="center" width="40% " />


### 2- Uploading to WordPress Dashboard

1. Navigate to the 'Add New' in the plugins dashboard.
2. Navigate to the 'Upload' area.
3. Select the plugin zip file from your computer.
4. Click 'Install Now'
5. Activate the plugin in the Plugin dashboard.
6. Enable auto-updates to get the latest plugin updates seamlessly.

![WordPress Plugins list showing the UPayments plugin](https://files.readme.io/ffee7489d4305cfb40a07b3a5fc1706cfa5f273d597df48f33b54b57a07445f9-image.png)

### OR Using FTP

1. Download the plugin zip file.
2. Extract the zip file to your computer.
3. Upload the directory to the '/wp-content/plugins/' directory.
4. Activate the plugin in the Plugin dashboard.
5. Enable auto-updates to get the latest plugin updates seamlessly.

![WordPress Plugins list showing the UPayments plugin](https://files.readme.io/ffee7489d4305cfb40a07b3a5fc1706cfa5f273d597df48f33b54b57a07445f9-image.png)

### 3- Plugin Configuration

- Navigate to Settings under WooCommerce
- Click on "Payments" under Settings, then click the "Manage" button.

![WooCommerce Settings, Payments tab with UPayments and the Manage button](https://files.readme.io/e324c6390594942d5fca81d1a0496a5001f7309b0e8f72b13c95db9a73448f0b-image.png)

- **"Active" checkbox:** Activate the payment method by enabling it (if inactive)
- **Description:** Fill with the instructions that the customer will see on checkout (Optional)
- **API Key:** Copy the API key from the UPayments Dashboard under [Payment Gateway Details](https://my.upayments.com/api-service/plans) → **Merchant API Detail** (Non-whitelabeled API Key or Whitelabeled API Key, depending on your setup)
- **Secret Key (HMAC):** Copy **Secret Key (HMAC)** from the UPayments Dashboard under [Payment Gateway Details](https://my.upayments.com/api-service/plans) → **Merchant API Detail**. If you leave it empty, UPayments handles HMAC signing for you.
- **Debug:**  Enable/disable debug mode, which logs the requests and responses of UPayments to the debug.log file located in the wp-content/plugins/UPayments/ directory.
- **Test Mode:** Enable test mode to be able to test the plugin on sandbox environment.
- **Show paid orders as "Completed"?:** If enabled, all paid orders will be marked as completed.
- **Use New Design:** If enabled, the plugin's modern design will be displayed; else if disabled classic design will be displayed
  - **Enable Save Card:** If enabled, Allow customers to save card details **(Tokenization)** - this feature allowed only in the modern design.
- **Enable Multimerchant:** If enabled, Handle Merchant Account & Charges
  - **Multimerchant Account:** Manage IBAN and charges for Main-Merchant.
- Click "Save Changes"

<br />

![UPayments WooCommerce plugin settings with the Payment Page Language field highlighted](https://files.readme.io/7339ddec387bb79c2bf8715fbd7e3cbd0c1ecc2fb4c84c06523468fd7beb3088-image_8.png)

<br />

