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
# Installing Shopify App

Please follow the steps mentioned in the video

<HTMLBlock>{`
<iframe width="100%" height="315" src="https://www.youtube.com/embed/2VZD56rJRQw?si=EdoVOIt9SxQeQPTQ&amp;controls=0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
`}</HTMLBlock>

<br />

Or you can follow the steps below

1. Click this installment link directly [https://accounts.shopify.com/store-login?no_redirect=true&redirect=%2Fadmin%2Fsettings%2Fpayments%2Falternative-providers%2F65961985](https://accounts.shopify.com/store-login?no_redirect=true\&redirect=%2Fadmin%2Fsettings%2Fpayments%2Falternative-providers%2F65961985)  
   and then go to **step no. 4**

   **OR**

   UPayments Shopify Plugin publicly listed on Shopify's Payment Providers. You can search for us by going to **Shopify Admin** > **Settings** > **Payments** > **Add Payment Method** > **Search by Provider**

   <Image border={false} src="https://files.readme.io/51c1c3bfdf05ce9c4610ef6caa7bdd8b533ff779e85e87fd1f6ade4890516007-image.png" />
2. You can find our plugin from the [Shopify App](https://apps.shopify.com/upayments-1) link
3. Click the 'Install' button
4. Enter your Shopify Store link
5. If you're not logged into your store, it will prompt you to log in to your Shopify Store Admin
6. Add your Store link
7. You will see a screen asking you to approve the permissions that the app requires. Review these permissions & Click “Install app” to proceed.

<Image align="center" border={false} width="80% " src="https://files.readme.io/7e3915c6aec9417004bbc7a635b0026dd5dbede28ab08e943216c57e9078a8ee-image.png" />

5. Your UPayments app will be installed successfully

<Image align="center" border={false} width="80% " src="https://files.readme.io/6083314564c8e7610a6fa8faa57eb3cc327d1e61cd6280cb42c5df0a92437ce3-image.png" />

6. Activate your plugin.

<Image align="center" border={false} width="75% " src="https://files.readme.io/ba34e238ea8e8efb38b1b0ff07cc25cd0b28feff65e33df16a50acf0a55e3f3d-image.png" />

<br />

# Configuring your Shopify App

## Configure for Test Payments

<br />

1. To try out test transactions, go to Shopify Admin > Settings > Payments > 'UPayments ' settings
2. Enable '**Test mode**' , toggle switch to try out test transactions on your Shopify Store

<br />

<Image align="center" border={false} width="60% " src="https://files.readme.io/d4b3a2098571b7e37941b948b1d47bd943d85db98d97ed3a2c27d8dd556c1d0a-image.png" />

2. Go to your Shopify store,
3. Add a product to the cart,
4. Proceed to Checkout
5. Choose UPayments Payment Method
6. Click 'Pay now'
7. You will be redirected to UPayments Payment Page
8. Choose the desired payment method (KNET & CC are the payment methods that are available in Test mode)
9. Test Card details for KNET & Credit Card can be found in [https://developers.upayments.com/reference/test-cards](https://developers.upayments.com/reference/test-cards)
10. Complete payment

<br />

> 🚧 Important Note
>
> * Please contact [support@upayments.com](mailto:support@upayments.com) to enable the Shopify feature for your account.
> * This Shopify plugin works for Non whitelabeled API users only

## Configure for Real Payments

1. Once Shopify feature is enabled from UPayments, go to Shopify Admin > Settings > Payments > UPayments
2. Click on 'More actions' dropdown > **Manage**

   <Image align="center" border={false} width="80% " src="https://files.readme.io/38e5ffd3c7639f1db6a044ea2674e2faa04db91bc3dd8aca5094d5e2cefcb1a5-image.png" />
3. Enter your **Production API Key** and click**Submit**

<Image align="center" border={false} width="50% " src="https://files.readme.io/f09e6ad7038827b1b7603667e0960921da0bce96e1231e934ccfd455af7867dc-image.png" />

<br />

3. Ensure the Test mode toggle is disabled
4. In your Store, add items to cart
5. Proceed to Checkout
6. Choose UPayments Payment Method
7. Click Pay now
8. You will be redirected to UPayments Payment Page
9. Choose the desired payment method
10. Complete payment

# Shopify Multi-vendor

**Steps**:

1. Contact [support@upayments.com](mailto:support@upayments.com) to enable Shopify Multi-vendor feature
2. Once enabled, go to Shopify Admin > Settings > Payments > UPayments
3. Click on '**More actions**' dropdown > **Manage**
4. Add the Main Vendor's API key, Sub-vendor's IBAN, Main Vendors Commisions for KNET and Credit Card transactions
5. Click Submit.

<Image border={false} src="https://files.readme.io/10c1d4ac5786429b60c009e1f8f53dc0b6241577e40a3af8f710e96aac4ace1a-image.png" />
