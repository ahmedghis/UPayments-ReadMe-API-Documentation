---
title: iOS SDK
excerpt: >-
  The Native iOS SDK (uInterfaceSDK) allows you to integrate UPayments payment
  processing directly into your iOS applications . It handles checkout UI
  presentation, 3D Secure bank redirects via WebKit, and native Apple Pay via
  PassKit
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Integration options

| Option | What the customer sees | Availability |
| :--- | :--- | :--- |
| **Standard integration** (this page) | The SDK shows the UPayments checkout inside your app, including 3D Secure pages in an in-app web view. | Available |
| [**Native iOS integration**](https://developers.upayments.com/reference/native-ios-integration) | The card sheet and Apple Pay sheet appear natively on the device, with no intermediate checkout page. | Available for native iOS apps |
| [**Native integration for web apps**](https://developers.upayments.com/reference/native-web-integration) | The same native experience for web apps opened on iOS devices. | Coming soon |

The SDK supports all the features available in a direct API integration.

<Callout icon="🔐" theme="info">
  ### Keep your credentials safe

  Never hard-code your API Key or Secret Key (HMAC) in your app's source code, bundle or config files. See [Protecting your keys in mobile apps](https://developers.upayments.com/reference/sdks#protecting-your-keys-in-mobile-apps) for the recommended setup.
</Callout>

## 🚀 Key Features & Supported Payment Methods

* **Supported Payment Methods (iOS):&#x20;**&#x4B;NET (Kuwait Debit), Credit/Debit Cards (Visa, Mastercard, Amex), and Apple Pay (Native PassKit or Hosted). (Note: Google Pay and Samsung Pay are not supported on iOS).
* **Automated Web Redirection:&#x20;**&#x4D;anages 3D Secure modal verification cleanly inside an in-app web view.
* **Native Apple Pay:** Automatically presents the native biometric payment sheet when supported and configured.
* **Environment Switching:&#x20;**&#x45;asily toggle between `.sandbox `and `.production` environments.

## 📋 Requirements & Prerequisites

- **iOS Deployment Target:** iOS 13.0 or higher
- **Swift Version:&#x20;**&#x53;wift 5.0+
- **Xcode Version:** Xcode 14.0 or newer
- **Frameworks:&#x20;**&#x4E;ative Apple frameworks (UIKit, WebKit, PassKit, Foundation) plus the uInterfaceNative companion dependency.

## 📦 Installation

### Swift Package Manager (SPM)

Swift Package Manager is the primary and recommended distribution method for `uInterfaceSDK`.

1. In Xcode, navigate to File → Add Packages.
2. Enter the repository URL: <Anchor target="_blank" href="https://github.com/upaymentskwt/uInterface-iOS">GitHub repository</Anchor>
3. Set the Dependency Rule to **Up to Next Major Version** (e.g., starting from 2.0.0) and select your application target.

<Callout icon="far fa-circle-info" theme="info">
  ### Note on CocoaPods

  CocoaPods distributions (`uInterfaceSDK.podspec`) contain legacy versions (v1.1.2). For all new integrations using v2.0+, please use **Swift Package Manager (SPM)**
</Callout>

## 🛠 Workflow & Integration Steps

The native iOS integration follows a streamlined three-phase workflow:

1. **SDK Initialization:** Configure the SDK once during application startup using your API credentials and environment settings.
2. **Payment Execution:&#x20;**&#x41;ssemble your order information and launch the payment process directly inside your app. The SDK automatically manages payment method selection, native Apple Pay sheets, and 3D Secure verification pages.
3. **Result Handling & Verification:&#x20;**&#x43;apture the local transaction completion callback to update your frontend user experience.

**👉 Implementation Guidelines & Code Samples:**<br />For step-by-step technical guides, complete Swift code samples, and data model references, please refer directly to the <Anchor target="_blank" href="https://github.com/upaymentskwt/uInterface-iOS">official UInterface-iOS GitHub Repository</Anchor>.

<Callout icon="far fa-triangle-exclamation" theme="warn">
  ### CRITICAL: Inspecting Payment Status & Order Fulfillment

  **🚨 IMPORTANT SECURITY WARNING:** Receiving a completion callback in your mobile app does NOT automatically mean the payment was captured or paid.<br />The SDK returns a callback whenever the checkout interaction completes (including when a payment is declined or cancelled by the user). Merchants MUST inspect the transaction status field to confirm whether the status is CAPTURED versus DECLINED or CANCELED.
</Callout>

## 🔒 Verification & Security Best Practices

**Server-Side Source of Truth**<br />To prevent fraud and tampering, **never fulfill orders solely based on in-app callbacks:**

1. **Webhook (**`notificationURL`**):** Rely on your backend webhook as the primary source of truth for payment status.
2. **Status Inquiry:&#x20;**&#x51;uery the `/api/v1/get-payment-status/{track_id}` endpoint from your backend if a webhook is delayed.

## UInterface IOS SDK Example app

* [Github Link](https://github.com/upaymentskwt/uInterface-iOS)
* [Cocopods](https://cocoapods.org/pods/uInterfaceSDK)