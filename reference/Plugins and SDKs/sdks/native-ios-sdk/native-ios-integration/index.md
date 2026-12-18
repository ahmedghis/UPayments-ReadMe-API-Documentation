---
title: Native iOS Integration
excerpt: >-
  Show the card and Apple Pay payment sheets natively in your iOS app, without redirecting the customer to an intermediate checkout page.
deprecated: false
hidden: false
metadata:
  robots: index
---
With the native iOS integration, the payment sheet for cards and Apple Pay appears directly on the customer's iOS device. The customer pays without being redirected to an intermediate UPayments checkout page.

This option is available now for **native iOS apps**. A native option for web apps is [coming soon](https://developers.upayments.com/reference/native-web-integration).

## Before you start

* Complete the requirements and installation steps on the [iOS SDK](https://developers.upayments.com/reference/native-ios-sdk) page (iOS 13.0+, Swift 5.0+, Xcode 14.0+, `uInterfaceSDK` v2.0+ via Swift Package Manager, plus the `uInterfaceNative` companion dependency).
* Never hard-code your API Key or Secret Key (HMAC) in your app's source code, bundle or config files. See [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps) for the recommended setup.
* For Apple Pay, you also need an Apple **Payment Processing Certificate**, created together with UPayments (see the [Go-Live Guide](https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide)).

## How it works

1. **Initialize the SDK** once at app start-up with your credentials and environment (`.sandbox` or `.production`).
2. **Start the payment** with your order details. The SDK presents the native card sheet or the Apple Pay sheet on the device.
3. **Handle the result** in the SDK's completion callback to update your app's screens.
4. **Confirm the payment on your server** before fulfilling the order (see below).

For Swift code samples and data models, see the [uInterface-iOS GitHub repository](https://github.com/upaymentskwt/uInterface-iOS).

<Callout icon="far fa-triangle-exclamation" theme="warn">
  ### Confirm every payment on your server

  The completion callback in your app does not mean the payment was captured. Rely on your webhook (`notificationUrl`) as the source of truth, and call `GET /api/v1/get-payment-status/{track_id}` from your backend if the webhook is delayed. Only fulfill orders whose result is `CAPTURED`.
</Callout>

## Testing and going live

Native Apple Pay can't be tested in sandbox. Follow the [Go-Live Guide](https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide) to exchange certificates with UPayments, run a live test transaction and go live.
