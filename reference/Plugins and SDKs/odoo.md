---
title: Odoo
excerpt: 'Install and configure the UPayments payment module for Odoo 17.'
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

## Installation and Setup of Odoo Version 17

Latest version of UPayments Plugin is now available [https://apps.odoo.com/apps/modules/17.0/odoo_upayments](https://apps.odoo.com/apps/modules/17.0/odoo_upayments "https://apps.odoo.com/apps/modules/17.0/odoo_upayments")

1. Click on Settings 

<Image alt="Odoo apps menu with Settings highlighted" align="center" width="60% " src="https://files.readme.io/646e770898e5ae819142bb67c6f1381267e02fa1337a791e6f19e3b7f3fb827c-image.png" />

<br />

2. Enable online payments from the Sales, Accounting and Invoicing Module.

<Image alt="Odoo Sales settings with Online Signature and Online Payment enabled" align="center" width="60% " src="https://files.readme.io/a228d495ee1546321f612d91c7b9b43019a1b01db2d7dd3adf68f20159b37cd6-image.png" />

<br />

#### Accounting

<Image alt="Odoo Accounting settings with Invoice Online Payment enabled under Customer Payments" align="center" width="60% " src="https://files.readme.io/a0238963176c107baae701a5c3225c27cc2b4229e34f71a8c15cae53a27bd59c-image.png" />

<br />

#### Invoicing

<Image alt="Odoo Invoicing settings with Invoice Online Payment enabled under Customer Payments" align="center" width="60% " src="https://files.readme.io/265e526cc7e0b86b93f96d3546c54d62a8bdf792a209927da7de67e775128d5c-image.png" />

#### Settings

1. Payment Acquirers>UPayments

<Image alt="Odoo Payment Acquirers, UPayments set to Test Mode with the Application Key field" align="center" width="60% " src="https://files.readme.io/8fc7add45b7c89e3a10eaaf6efd4ace423338f5bff61b0334ef89039eb349994-image.png" />

<br />

2. Enter the API key in the payment provider and set the state to Enabled to activate the UPayments provider.
3. Test API Keys (Bearer Token)
   * Production API Key (Bearer Token): Contact [support@upayments.com](mailto:support@upayments.com) or +965 1809888. A non-encrypted API Token can be used for the Bearer Token.

<Callout icon="📘" theme="info">
  ### Test API Keys (Bearer Token)

  * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API: **NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL**

  (or)

  * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T**
</Callout>

2. Enable the KWD currency, as it is essential. Otherwise, refund issues may occur since UPayments processes amounts in KWD.

<br />

<Image alt="Odoo Invoicing settings showing the company's main currency and the Currencies link" align="center" className="border" width="50% " border={true} src="https://files.readme.io/c01269b7eed18d37258b969e6276454898f6f2ba6557e0ce4164e11b8a473b73-image.png" />

5. Set up Multi Currency if the Product is sold in any currency other than KWD

<Image alt="Odoo Currencies list with the Active switches" align="center" className="border" width="60% " border={true} src="https://files.readme.io/cdef21f1e21f1cb445c9a4527841d13b8e37e3fb84b9d4aeaa26e98d9c7646c6-image.png" />

<br />

## Functional Features

#### Sales Module > Odoo 17

1. ### Select Sales Module

<Image alt="Odoo apps menu with Sales highlighted" align="center" width="50% " src="https://files.readme.io/a51514a285c367b3de98f1adc42b37e3ec803366efc1b58e35f7174ad7f4c97a-image.png" />

<br />

2. Generate Sales order

<Image alt="Odoo sales order (quotation confirmed as a sales order)" align="center" width="50% " src="https://files.readme.io/b9feb5076dba7e2a1dba6f4d15e6928e4d9f8e5fb1932a2f71ab661f2080d358-image.png" />

<br />

3. Click on the Settings button to generate a Payment Link

<Image alt="Odoo sales order with the Create Invoice button highlighted" align="center" width="50% " src="https://files.readme.io/9bac9d8e6194e25f969a8b2552cc321971b4cc3f699ea2ab03d87739ba378964-image.png" />

<br />

4. Copy the Payment link or Click on the Send Email button to send the payment link via email

<Image alt="Odoo sales order actions menu with Generate a Payment Link" align="center" width="50% " src="https://files.readme.io/214fb1d3cbfba7a7760d58dea7ed3e03fa714bf58725032a2bbe0e411487be90-image.png" />

<br />

5. Click on Create Invoice

<Image alt="Odoo Create Invoices dialog with Regular invoice selected" align="center" width="50% " src="https://files.readme.io/5415a0faa1610f7f7d85689c753d1ca629d125283adbd404c0c9d13c825b7cd9-image.png" />

<br />

6. Click on Generate payment link from invoice

<Image alt="Odoo draft invoice with Generate a Payment Link in the actions menu" align="center" width="50% " src="https://files.readme.io/b74fb232825d32c4a127a123b0cd3276260a8391ab7a688cc32651835432d8e9-image.png" />

<br />

7. Click on Payment Transaction details 

<Image alt="Odoo customer invoice marked Paid with the Payment Transaction button" align="center" width="50% " src="https://files.readme.io/80e3443a610cc8df062785e7aeb744f04372a6bf9298a442976cf36bfc6d277b-image.png" />

<br />

8. Select the payment in case of multiple payment attempts for the same order

<Image alt="Odoo Payment Transactions list showing the UPayments transactions and their status" align="center" width="60% " src="https://files.readme.io/3d7d68ffe994476879974a552eed135c861b87286ddc6208185231eb37133fec-image.png" />

<br />

9. Click on Check payment status

<Image alt="Odoo payment transaction details for a UPayments payment" align="center" width="70% " src="https://files.readme.io/875489eb24d9f3864a42c63be70969f2928734d82d2698ef5d3ccbbd9775a09d-image.png" />

<br />

10. Click on Check payment status, and the System will return the payment status

### Refund

1. In case of a refund, go to the invoice of the payment

<Image alt="Odoo payment transaction with the Check Payment Status button and the status bar" align="center" width="60% " src="https://files.readme.io/171c9f4513496fe7ccb6cb8caf354eb925f90106e022a6eb15c721b5a5cd6ec6-image.png" />

<Image alt="Odoo customer invoice marked Paid" align="center" width="50% " src="https://files.readme.io/03c686d972b5f720a47d78f3de68bfde5d7eb1e473e14828862ca2f2c917a4e5-image.png" />

<br />

2. Click on the Payment info icon and click on View

<Image alt="Odoo invoice with the Journal Entry Info popup for the UPayments payment" align="center" width="50% " src="https://files.readme.io/f91d8bdb0532de783e8a5f064f33398fbab0f5eaf334dc9543f2343a77a5b449-image.png" />

<br />

3. Click on the Refund Button (Note: The refund option is only available if payment is made online)

<Image alt="Odoo payment record with the Refund button" align="center" width="50% " src="https://files.readme.io/73edfc1ee2256f616a4ef1ec4f636d1795131dfb1b161c6374525d6485bace5f-image.png" />

<br />

4. Enter the amount to be Refunded 

<Image alt="Odoo Refund dialog with the refund amount field" align="center" width="60% " src="https://files.readme.io/8f4ceed944572898de04bf7004aaf234eccf5975890045de8d3c2d01b64751c7-image.png" />

<br />

### Partial or full Refund

1. Click on Refund Smart Button

![Odoo payment record showing the linked refund after a refund](https://files.readme.io/b5419c14993ec461ad79292aef9a247c9edd9363040c5df26a0548454c7b6913-image.png)

<br />

### Subscription Module >Odoo 17

1. Click on Subscription Module

![Odoo apps menu with Subscriptions highlighted](https://files.readme.io/3e1c38467b7c7ec5c0aff334b3381ff2cefcb93ce87960d20f2c2b72b0f615d1-image.png)

<br />

2. Create Subscription Plan sales order

![Odoo subscription order with a monthly recurring plan](https://files.readme.io/be629eff44805689183c1adcd5e70d6adfc8e90e0c347a10f96ccc39e1b344bd-image.png)

<br />

<br />

3. Generate a Payment link from the Sales order

![Odoo subscription actions menu with Generate a Payment Link](https://files.readme.io/11703046f04e8da3745fa3fb9672751551f275e2467294c0718d412e8fae9602-image.png)

<br />

4. Create an Invoice, and we can also generate a payment link

![Odoo draft subscription invoice with Generate a Payment Link in the actions menu](https://files.readme.io/2f94304b1a99c9f83ae4354eeaeda1bdeb7d4077df8ca0a94370bc6272cbfeee-image.png)

<br />

5. Invoice is marked paid

![Odoo subscription invoice marked Paid](https://files.readme.io/276bd033128b29fd85f2920efb97f324233d0e59438563eb6acaff52208a52c1-image.png)

<br />

6. Check Payment Transaction details

![Odoo subscription invoice marked Paid after the customer paid the link](https://files.readme.io/76e93d6dfb66b4744d4fb3a72ac5d7b2116c21fce3d12778895b1771ecb55d41-image.png)

### E-Commerce Module - Odoo 17

1. Click on the Website module
2. Click on Shop and select the product
3. Click on Add to cart and go to checkout
4. Payment Method will appear based on the API Key (If White label or Non-White label is enabled)
5. Process the payment
6. Sales order and Invoice are created check the payment transaction details