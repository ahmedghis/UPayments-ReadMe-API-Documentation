---
title: SDKs
excerpt: 'Native UPayments SDKs for iOS and Android, and how to keep your keys out of the app.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

UPayments provides native SDKs for iOS and Android. They support all the features available in a direct API integration.

| Platform | How to integrate |
| :--- | :--- |
| iOS (Swift) | [iOS SDK](https://developers.upayments.com/reference/native-ios-sdk): standard integration, or native integration with an in-app payment sheet |
| Android (Kotlin/Java) | [Android SDK](https://developers.upayments.com/reference/native-android-sdk) |
| Flutter, React Native, Capacitor, Cordova | No SDK. Integrate through the [direct APIs](https://developers.upayments.com/reference/addcharge) |

<Callout icon="🔐" theme="info">
  ### Keep your credentials safe

  Never hard-code your API Key or Secret Key (HMAC) in your app's source code, bundle or config files. See [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps) for the recommended setup.
</Callout>

## Protecting your keys in mobile apps

Anything shipped inside an app can be extracted, so treat any key that reaches a device as exposed. Use one of these setups, in order of preference.

### Recommended: keep both keys on your server

1. Your app sends the order to **your** backend (authenticated with your own user session).
2. Your backend calls [Make Charge](https://developers.upayments.com/reference/addcharge) with the API Key and an `X-Signature` made with the Secret Key (HMAC), and returns only `data.link` to the app.
3. The app opens `data.link` in an in-app browser tab (`SFSafariViewController` / `ASWebAuthenticationSession` on iOS, Custom Tabs on Android).
4. Your backend confirms the result from the signed webhook (`notificationUrl`) or [Get Payment Status](https://developers.upayments.com/reference/checkpaymentstatus), and the app asks your backend for the order status.

This works for every app, including Flutter, React Native, Capacitor and Cordova, and the keys never leave your server.

### If you use the native SDK

The native SDKs are initialized with your credentials on the device. To limit exposure:

* Don't put the keys in source code, the app bundle, build config files or your repository.
* Deliver them from your backend at runtime, over HTTPS, only to signed-in users, just before a payment.
* Keep them in memory, or in the Keychain (iOS) / Android Keystore-backed storage if you must keep them. Never write them to logs, analytics or crash reports.
* Still confirm every payment on your server (webhook or Get Payment Status), never from the SDK callback alone.
* If you believe a key has been exposed, contact UPayments support to have your keys reissued.
