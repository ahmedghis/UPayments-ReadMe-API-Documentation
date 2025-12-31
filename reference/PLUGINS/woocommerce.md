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

Download the WooCommerce plugin (zip file) from our [GitHub repository.](https://github.com/upaymentskwt/woocommerce/tree/upayments-V3.0.2)

<Image align="center" border={false} width="40% " src="https://files.readme.io/b9e44cb-image.png" />

### 2- Uploading to WordPress Dashboard

1. Navigate to the 'Add New' in the plugins dashboard.
2. Navigate to the 'Upload' area.
3. Select the plugin zip file from your computer.
4. Click 'Install Now'
5. Activate the plugin in the Plugin dashboard.

### OR Using FTP

1. Download the plugin zip file.
2. Extract the zip file to your computer.
3. Upload the directory to the '/wp-content/plugins/' directory.
4. Activate the plugin in the Plugin dashboard.

<Image border={false} src="https://files.readme.io/b21dfa9b3f2452e4024a826df4a4c9fe54c03173eee66eebe9f28b2050f9471a-image.png" />

### 3- Plugin Configuration

* Navigate to Settings under WooCommerce
* Click on "Payments" under Settings, then click the "Manage" button.

<Image border={false} src="https://files.readme.io/e324c6390594942d5fca81d1a0496a5001f7309b0e8f72b13c95db9a73448f0b-image.png" />

* **"Active" checkbox:** Activate the payment method by enabling it (if inactive)
* **Description:** Fill with the instructions that the customer will see on checkout (Optional)
* **API Key: **Copy the API keys from the UPayments Web Dashboard under Settings > Payment Gateway > API Keys
* **Debug: **Enable/disable debug mode, which logs the requests and responses of UPayments to the debug.log file located in the wp-content/plugins/UPayments/ directory.
* **Test Mode:** Enable test mode to be able to test the plugin on sandbox environment.
* **Show paid orders as "Completed"?:** If enabled, all paid orders will be marked as completed.
* **Use New Design:** If enabled, the plugin's modern design will be displayed; else if disabled classic design will be displayed
  * **Enable Save Card:** If enabled, Allow customers to save card details **(Tokenization)** - this feature allowed only in the modern design.
* **Enable Multimerchant:** If enabled, Handle Merchant Account & Charges
  * **Multimerchant Account:** Manage IBAN and charges for Main-Merchant.
* Click "Save Changes"

<br />

<Image border={false} src="https://files.readme.io/8c33a3b893b11d86f276d5716bf92b908828b25614b5717df8847ec326df3255-image.png" />

<br />

***

<br />

## Q: How do I resolve issues with UPayment not appearing or functioning with the new WooCommerce Checkout Block?

**A:** The UPayment feature is currently not natively supported by the new WooCommerce Checkout Block experience. You can resolve this issue immediately by reverting your checkout page to use the classic WooCommerce shortcode.

**Please follow these steps:**

* Checkout Block Workaround  
  Go to your Admin Dashboard.
* Navigate to Pages -> Checkout -> Edit.
* In the right corner of the editor, look for the three dots (...). Click on them and select "Code editor."
* You will see a code block similar to this:

```php
<!-- wp:woocommerce/checkout --> <div class="wp-block-woocommerce-checkout alignwide wc-block-checkout is-loading"><!-- wp:woocommerce/checkout-fields-block -->
```

<Callout icon="🚧" theme="warn">
  **Important:** Before making any changes, we highly recommend you copy this entire code and save it as a backup.
</Callout>

Replace the entire existing code block with this single line:

```php
<!-- wp:shortcode -->[woocommerce_checkout]<!-- /wp:shortcode -->
```

* Click "Save."
* Refresh your checkout page to confirm that the UPayment option is now working correctly.

This action forces WooCommerce to use the traditional checkout structure, which is fully compatible with UPayment.

If you would prefer our support team to perform this configuration for you, please reach out with the necessary administrator credentials.

### Plugin Version

The latest version of our plugin, which includes other recent stability fixes, can be found here: [https://drive.google.com/file/d/1wuWfp4PdM8qlV0seroT2z2TGAPCs94Zu/view?usp=sharing](https://drive.google.com/file/d/1wuWfp4PdM8qlV0seroT2z2TGAPCs94Zu/view?usp=sharing)
