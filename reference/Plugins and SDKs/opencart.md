---
title: 'OpenCart'
excerpt: 'Install and configure the UPayments payment extension for OpenCart 4.0.2.2.'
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

## Prerequisites

* UPayments account
* OpenCart 4.0.2.2

## Installation

1. Download Opencart plugin from this [link](https://github.com/upaymentskwt/opencart)
2. Extract zip file.
3. Sign in to your OpenCart 4 admin.
4. Go to Extensions > Installer
5. Click on the Upload icon, and then select the upay.ocmod.zip file from extracted folder.
6. Click on the Install icon of UPayments in the list of installed extensions.

<Image alt="OpenCart Extension Installer page with the Upload button" align="center" className="border" border={true} src="https://files.readme.io/287cff0-image.png" />

7. Click on the Install icon of 'UPayments' in the list of installed extensions.

<Image alt="OpenCart extensions list showing UPayments with the Install button" align="center" className="border" border={true} src="https://files.readme.io/85e6850-image.png" />

6. Once installed, click on the Extensions option in the main menu.
7. Select Extensions and then Payments inside the Choose the extension type.
8. In the extensions list of Payments below, find UPay, and then click on the Install icon.

<Image alt="OpenCart Payments list with UPayments disabled and the Install button" align="center" className="border" border={true} src="https://files.readme.io/926df52-image.png" />

### You need to make two specific extra actions in the OpenCart Admin

1. Enable Telephone Display and Telephone Required at System > Settings > Edit your Store > Option > Account
2. Enable the Option Lax in Session Same-Site Cookie at System > Settings > Edit your Store > Server

## Configuration

1. Sign in to your OpenCart Admin.
2. Go to Extensions > Extensions > Payments > Upayments > Edit Icon.

<Image alt="OpenCart Payments list with UPayments installed and the Edit button" align="center" className="border" border={true} src="https://files.readme.io/ab2a856-image.png" />

3. On the UPay configuration page enter all details & Click on save Button

<Image alt="OpenCart Edit UPayments settings: API key, order status, geo zone, status and sort order" align="center" className="border" border={true} src="https://files.readme.io/addbe2d-image.png" />
