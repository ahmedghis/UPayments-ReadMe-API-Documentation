---
title: Go-live Checklist
excerpt: 'What to change and check before you accept real payments - production URL, keys, KYC, webhook signatures.'
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
Once your test transactions are well tested and your application is ready to start collecting payments, use the live URL found below.

- Update your Sandbox endpoints (to the Production endpoints by prefixing the below URL)
- **Production API**: `https://uapi.upayments.com/api/v1/`
- **Example**: `https://sandboxapi.upayments.com/api/v1/charge` will now be replaced to `https://uapi.upayments.com/api/v1/charge`
- **Production API Key (Bearer Token)**:
  - If you have availed the UInterface API, you can find your API Key (Bearer Token) and Secret Key (HMAC) in the UPayments Dashboard under <Anchor target="_blank" href="https://my.upayments.com/api-service/plans">Payment Gateway Details</Anchor> → **Merchant API Detail**
  - Contact us at [support@upayments.com](support@upayments.com) or [+965 1809888](https://wa.me/9651809888). API Key Token can be used for the Bearer Token Authorization.

<br />

<Callout icon="📘" theme="info">
  ### Note

  To start receiving real payments, ensure your UPayments account is Verified as part of our "<Anchor target="_blank" href="https://help.upayments.com/en/support/solutions/150000066323">Know your Customer</Anchor>" (KYC) obligations.
</Callout>

## Security and account configuration

Before accepting live payments, also make sure that:

- **Secret Key (HMAC):** Your server uses the **production** Secret Key (HMAC) from **Payment Gateway Details → Merchant API Detail** in the UPayments Dashboard to sign requests. Sandbox and production secrets are different. See <Anchor target="_blank" href="https://developers.upayments.com/reference/hmac-authentication">HMAC Authentication</Anchor>.
- **Webhook signatures:** Your `notificationUrl` handler verifies the `X-Timestamp` and `X-Signature` headers on every notification before updating an order. See <Anchor target="_blank" href="https://developers.upayments.com/reference/validating-incoming-webhook-signatures">Validating Incoming Webhook Signatures</Anchor>.
- **Notification URL:** Your production `notificationUrl` is publicly reachable over HTTPS.
- **Whitelabel:** If you use a whitelabel checkout, whitelabel is activated for your **production** API key by your UPayments Account Manager.
- **Account features:** Any features you use (for example multi-merchant or multi-currency) are enabled on your live account.
- **Apple Pay in native iOS apps:** Complete the <Anchor target="_blank" href="https://developers.upayments.com/reference/native-apple-pay-integration-go-live-guide">Native Apple Pay Go-Live Guide</Anchor>.

## Invoices for your live transactions

Live transactions can be verified by referring to the Invoices on the <Anchor target="_blank" href="https://my.upayments.com/invoice/normal-invoices">UPayments Dashboard</Anchor>.


<Image src="https://files.readme.io/b2e8be2-image.png" align="center" width="75% " />


Invoices can be found on your UPayments Portal -> **Invoices** section for successful and failed transactions.

Payment details, including payment time, payment status, payment method, unique order ID, and unique track ID, can be found inside the invoices


<Image src="https://files.readme.io/4a02ef5-image.png" align="center" width="75% " border={true} />


<Callout icon="🚧" theme="warn">
  ### Please Note:

  Live cards will need to be used for transactions on your Production environment.

  Test cards will not work on Production
</Callout>

<br />
