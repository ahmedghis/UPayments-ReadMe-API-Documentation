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
Once your test transactions are well tested and your application is ready to start collecting payments, use the live url found below.

- Update your Sandbox endpoints (from  to the Production endpoints by prefixing the below url 
- **Production API**: `<https://uapi.upayments.com/>`
- **Example**: `https://sandboxapi.upayments.com/api/v1/charge` will now be replaced to `https://uapi.upayments.com/api/v1/charge`
- **Production API Key (Bearer Token)**: Contact us at [support@upayments.com](support@upayments.com) or [+965 1809888](https://wa.me/9651809888).Non encrytpted API Token can can be used for the Bearer Token.

> 📘 Note
> 
> To start receiving real payments, ensure your UPayments account is Verified as part of our "[Know your Customer](https://help.upayments.com/en/support/solutions/150000066323)" (KYC) obligations.

## API Details for existing Merchants

If you have availed the UInterface API, you can find your API details (API Key or Bearer Token) from your UPay Dashboard

- **UPay **-> **API **-> **API Details** for UPayv2 (or)
- **[My Profile (Account)](https://upay.upayments.com/merchant/account)** -> **API Details** for UPayv1

## Invoices for your live transactions

Live transactions can be verified by referring to the Invoices on [UPay](https://upay.upayments.com/). 

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/b2e8be2-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "75% "
    }
  ]
}
[/block]


Invoices can be on found on your UPayments Portal -> **Invoices **section for succesful and failed transactions. Payment details including payment time, payment status, payment method, unique order ID and unique track ID can be found inside the invoices

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/4a02ef5-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "75% ",
      "border": true
    }
  ]
}
[/block]


> 🚧 Please Note:
> 
> Live cards will need to be used for transactions on your Production environment. 
> 
> Test cards will not work on Production