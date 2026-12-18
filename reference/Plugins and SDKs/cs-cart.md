---
title: CS-Cart
excerpt: 'Install and configure the UPayments payment plugin for CS-Cart 4.17.1 or later.'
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
* At Least CS-Cart 4.17.1

## Installation

Download your UInterface CS-Cart plugin from here  [GitHub repository.](https://github.com/upaymentskwt/cs-cart) and follow the below steps in order to get started

In CS-Cart Admin, Root administrator can upload the UPayments plugin/Add-on.

1. Go to the Add-ons → Manage add-ons page in the admin panel. Click on the gear button and select Manual installation.\
   ![CS-Cart Add-ons page with the gear menu open and Manual installation selected](https://files.readme.io/76d7c01-image.png)

2. In the opened pop-up window select the UPayments zip file file. Upload the file in zip format from the local computer (Local) or the server file system (Server).\
   ![CS-Cart Manual installation dialog for uploading the UPayments add-on archive](https://files.readme.io/f7b6e1b-image.png)

3. Then click Upload & Install.

4. The add-on installer will check the write permissions for files and folders.\
   If you do not have enough rights, you will receive a notification. Set write permissions to the specified folders on the web server, or grant FTP write access to these folders.

5. The add-on is installed.

## Configuration

1. Sign in to your CS-Cart Admin.
2. Go to the Add-ons → Manage add-ons page ->Click on UPayments\
   ![CS-Cart add-ons list showing the UPayments add-on (version 2.0) with status Active](https://files.readme.io/8c02c37-image.png)
3. Select settings tab enter details, Activate the addon and click on save button\
   ![CS-Cart UPayments add-on Settings tab with the API Key, Test mode and Description mode fields](https://files.readme.io/cd2a4ff-image.png)
