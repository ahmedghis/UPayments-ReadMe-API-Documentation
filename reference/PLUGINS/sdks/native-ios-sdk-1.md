---
title: Native IOS SDK
excerpt: >-
  The Native iOS SDK (uInterfaceSDK) allows you to integrate UPayments payment
  processing directly into your iOS applications . It handles checkout UI
  presentation, 3D Secure bank redirects via WebKit, and native Apple Pay via
  PassKit
deprecated: false
hidden: true
metadata:
  robots: index
---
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

<br />

## 🛠 Workflow & Integration Steps

```
1. Mobile App  ---> [Call Backend API] ---> Calls UPayments POST /charge
2. Mobile App  <--- [Receives Payment Link & Track ID] <--- Backend
3. Mobile SDK  ---> [Presents Payment UI] ---> Customer completes payment
4. Mobile SDK  ---> [Triggers Delegate Callback] ---> App handles Result
5. Backend     <--- [Receives Webhook] <--- UPayments Gateway
```

### Step 1: Create Charge Request (Backend)

Your backend initiates the payment request using the **Make Charge API** (`/api/v1/charge`):

* Pass `plugin.src: "ios-sdk"` in the request payload.
* Return the generated `data.link` and `data.trackId` to your iOS app.

### Step 2: Initialize & Present the SDK (iOS)

In your Swift ViewController, import the SDK and pass the generated payment link to launch the payment controller:

```swift
import UIKit
import uInterfaceSDK

class CheckoutViewController: UIViewController, UInterfacePaymentDelegate {

    override func viewDidLoad() {
        super.viewDidLoad()
    }

    @IBAction func startPaymentTapped(_ sender: UIButton) {
        // Payment link received from your backend call to /api/v1/charge
        let paymentUrl = "[suspicious link removed]"

        let paymentVC = UInterfacePaymentViewController(paymentUrl: paymentUrl)
        paymentVC.delegate = self
        
        self.present(paymentVC, animated: true, completion: nil)
    }

    // MARK: - UInterfacePaymentDelegate Methods

    func paymentDidSucceed(trackId: String, responseData: [String: Any]?) {
        print("Payment Successful for Track ID: \(trackId)")
        // Verify status with your backend before finalizing order
    }

    func paymentDidFail(trackId: String, error: String?) {
        print("Payment Failed for Track ID: \(trackId), Error: \(error ?? "Unknown")")
    }

    func paymentDidCancel(trackId: String) {
        print("Payment Canceled by User.")
    }
}
```

***

## ⚙️ Environment Configuration

| Environment    | Base URL                                   | Bearer Token                                                                                                                |
| :------------- | :----------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------- |
| **Sandbox**    | `https://sandboxapi.upayments.com/api/v1/` | `NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL `(Non-Whitelabel)<br />`Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T `(Whitelabel) |
| **Production** | `https://uapi.upayments.com/api/v1/`       | Found in UPayments Dashboard                                                                                                |

***

## 🔒 Verification & Security Best Practices

1. **Webhook-First Reconciliation:** Never mark an order as fulfilled based solely on the mobile delegate callback. Always rely on server-to-server **Webhooks** (`notificationUrl`) signed with HMAC authentication.
2. **Status Query Verification:** Use the **Get Payment Status API** (`GET /api/v1/get-payment-status/{track_id}`) from your backend to verify final status if the webhook is delayed.

## UInterface IOS SDK Example app

* [Github Link](https://github.com/upaymentskwt/uInterface-iOS)
* [Cocopods](https://cocoapods.org/pods/uInterfaceSDK)