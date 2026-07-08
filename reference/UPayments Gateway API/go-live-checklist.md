---
title: Go-live Checklist
excerpt: ''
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
  - If you have availed the UInterface API, you can find your API details (API Key or Bearer Token) from your UPay Dashboard in <Anchor target="_blank" href="https://my.upayments.com/api-service/plans">Merchant API Detail</Anchor> section
  - Contact us at [support@upayments.com](support@upayments.com) or [+965 1809888](https://wa.me/9651809888). API Key Token can be used for the Bearer Token Authorization.

<br />

<Callout icon="📘" theme="info">
  ### Note

  To start receiving real payments, ensure your UPayments account is Verified as part of our "<Anchor target="_blank" href="https://help.upayments.com/en/support/solutions/150000066323">Know your Customer</Anchor>" (KYC) obligations.
</Callout>

## Invoices for your live transactions

Live transactions can be verified by referring to the Invoices on the <Anchor target="_blank" href="https://my.upayments.com/invoice/normal-invoices">UPayment Dashboard</Anchor>.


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
