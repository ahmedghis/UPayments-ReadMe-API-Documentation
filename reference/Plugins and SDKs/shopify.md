---
title: Shopify
excerpt: Shopify UPayments App for Non Whitelabeled API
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

  UPayments handles HMAC signing for the Shopify app, so there is no Secret Key (HMAC) to enter.
</Callout>

## Installing Shopify App

Please follow the steps mentioned in the video

<HTMLBlock>{`
<iframe width="100%" height="315" src="https://www.youtube.com/embed/2VZD56rJRQw?si=EdoVOIt9SxQeQPTQ&amp;controls=0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
`}</HTMLBlock>

<br />

Or you can follow the steps below

1. Click this installment link directly [https://accounts.shopify.com/store-login?no_redirect=true\&redirect=%2Fadmin%2Fsettings%2Fpayments%2Falternative-providers%2F65961985](https://accounts.shopify.com/store-login?no_redirect=true\&redirect=%2Fadmin%2Fsettings%2Fpayments%2Falternative-providers%2F65961985)<br />and then go to **step no. 4**

   **OR**

   UPayments Shopify Plugin publicly listed on Shopify's Payment Providers. You can search for us by going to **Shopify Admin** > **Settings** > **Payments** > **Add Payment Method** > **Search by Provider**

   ![Shopify Add payment method search showing UPayments](https://files.readme.io/51c1c3bfdf05ce9c4610ef6caa7bdd8b533ff779e85e87fd1f6ade4890516007-image.png)
2. You can find our plugin from the [Shopify App](https://apps.shopify.com/upayments-1) link
3. Click the 'Install' button
4. Enter your Shopify Store link
5. If you're not logged into your store, it will prompt you to log in to your Shopify Store Admin
6. Add your Store link
7. You will see a screen asking you to approve the permissions that the app requires. Review these permissions & Click “Install app” to proceed.


<Image alt="Shopify Install app screen with the permissions UPayments needs" src="https://files.readme.io/7e3915c6aec9417004bbc7a635b0026dd5dbede28ab08e943216c57e9078a8ee-image.png" align="center" width="80% " />


5. Your UPayments app will be installed successfully


<Image alt="Shopify UPayments settings with payment method switches and Test mode" src="https://files.readme.io/6083314564c8e7610a6fa8faa57eb3cc327d1e61cd6280cb42c5df0a92437ce3-image.png" align="center" width="80% " />


6. Activate your plugin.


<Image alt="Shopify UPayments Test mode switch with the Activate button" src="https://files.readme.io/ba34e238ea8e8efb38b1b0ff07cc25cd0b28feff65e33df16a50acf0a55e3f3d-image.png" align="center" width="75% " />


<br />

<Callout icon="far fa-octagon-exclamation" theme="error">
  ### Store Email Must Be Unique&#x20;

  Make sure all stores using UPayments Shopify Plugin are using unique emails, and if you have only one email to apply for all stores, use unique email aliase for each store, example:

  Original email: [admin@upayments.com](mailto:admin@upayments.com)&#x20;

  First email alias: [admin+store1@upayments.com](mailto:admin+store1@upayments.com)&#x20;

  Second email alias: [admin+store2@upayments.com](mailto:admin+store2@upayments.com)&#x20;

  If you used same email address for all stores you will get the following error while installing the plugin:

  ![Error page showing a 400 Bad Request response](https://files.readme.io/e5a4676ddbdbf0c122a75173331d96ceab36f4ff2ae6450d076b8a661fda36ec-image.png)

  To change the Store's email address please check the following video

  <Embed title="" typeOfEmbed="youtube" url="https://www.youtube.com/watch?v=76zWkgdMksk" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252F76zWkgdMksk%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253D76zWkgdMksk%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252F76zWkgdMksk%252Fhqdefault.jpg%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />


</Callout>

## Configuring your Shopify App

### Configure for Test Payments

<br />

1. To try out test transactions, go to Shopify Admin > Settings > Payments > 'UPayments ' settings
2. Enable '**Test mode**' , toggle switch to try out test transactions on your Shopify Store

<br />


<Image alt="Shopify UPayments settings with Test mode switched off for real payments" src="https://files.readme.io/d4b3a2098571b7e37941b948b1d47bd943d85db98d97ed3a2c27d8dd556c1d0a-image.png" align="center" width="60% " />


2. Go to your Shopify store,
3. Add a product to the cart,
4. Proceed to Checkout
5. Choose UPayments Payment Method
6. Click 'Pay now'
7. You will be redirected to UPayments Payment Page<br />

   <Image alt="UPayments hosted payment page listing payment options for a KWD 12.000 order" src="https://files.readme.io/2dc4fe3f0bcf1b5e79e5a76e9d1845f371b18e22968fcf7e5e871ca16cbe35e9-image.png" align="center" width="600px" />

8. Choose the desired payment method (KNET & CC are the payment methods that are available in Test mode)
9. Test Card details for KNET & Credit Card can be found in [https://developers.upayments.com/reference/test-cards](https://developers.upayments.com/reference/test-cards)
10. Complete payment

<br />

<Callout icon="🚧" theme="warn">
  ### Important Note

  - Please contact [support@upayments.com](mailto:support@upayments.com) to enable the Shopify feature for your account.
  - This Shopify plugin works for Non whitelabeled API users only
</Callout>

### Configure for Real Payments

1. Once Shopify feature is enabled from UPayments, go to Shopify Admin > Settings > Payments > UPayments

2. Click on 'More actions' dropdown > **Manage**


   <Image alt="Shopify Payments with UPayments active and the More actions menu showing Manage" src="https://files.readme.io/38e5ffd3c7639f1db6a044ea2674e2faa04db91bc3dd8aca5094d5e2cefcb1a5-image.png" align="center" width="80% " />


3. Enter your **Production API Key** and click**Submit**


<Image alt="UPayments Shopify app page asking for the API Key" src="https://files.readme.io/f09e6ad7038827b1b7603667e0960921da0bce96e1231e934ccfd455af7867dc-image.png" align="center" width="50% " />


<br />

3. Ensure the Test mode toggle is disabled
4. In your Store, add items to cart
5. Proceed to Checkout
6. Choose UPayments Payment Method
7. Click Pay now
8. You will be redirected to UPayments Payment Page
9. Choose the desired payment method
10. Complete payment

## Shopify Multi-vendor

**Steps**:

1. Contact [support@upayments.com](mailto:support@upayments.com) to enable Shopify Multi-vendor feature
2. Once enabled, go to Shopify Admin > Settings > Payments > UPayments
3. Click on '**More actions**' dropdown > **Manage**
4. Add the Main Vendor's API key, Sub-vendor's IBAN, Main Vendors Commissions for KNET and Credit Card transactions
5. Click Submit.

![UPayments Shopify multi-merchant form with API key, IBAN, KNET charge and credit card charge fields](https://files.readme.io/10c1d4ac5786429b60c009e1f8f53dc0b6241577e40a3af8f710e96aac4ace1a-image.png)

<Callout icon="🖐️" theme="error">
  ## Regarding the multi-currency on the Shopify store

  As outlined in Shopify multi-currency documentation [Shopify Help Center | Multi-currency](https://help.shopify.com/en/manual/payments/shopify-payments/store-currency/multi-currency) it requires Shopify Payments to be enabled, we are not able to enable multi-currency with the UPayments gateway on Shopify. To enable multi-currency it will require use of Shopify Currency converter apps, because unfortunately, Shopify payments is regionally blocked by Shopify in Kuwait.
</Callout>