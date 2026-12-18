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

  Store your API Key and Secret Key (HMAC) in a secure secrets vault and load them at runtime. Never hard-code them in your app's source code or bundle.
</Callout>
