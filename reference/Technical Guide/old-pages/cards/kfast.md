---
title: KFAST
excerpt: ''
deprecated: false
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
KFAST is a convenient payment feature offered by KNET to save their card details securely, making future transactions with participating merchants quicker and easier.   

**Key benefits of KFAST:**

- **Faster checkout**: No need to re-enter card details for every purchase.  
- **Enhanced security:** Card details are stored securely on KNET's servers.
- **Wide acceptance: **KFAST is accepted by many online and offline merchants in Kuwait.

Steps to enable the KFAST feature:

1. Create a [customeruniquetoken ](https://developers.upayments.com/reference/createcustomeruniquetoken)
2. Pass the [customeruniquetoken ](https://developers.upayments.com/reference/createcustomeruniquetoken) in [charge](https://developers.upayments.com/reference/addcharge) API

The saved card details are stored by KNET and can be fetched using the customer unique token.

KFAST works with both Whitelabel and Non whitelabel API

> 🚧 Note
> 
> KFast is not available in sandbox mode

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/dd4e00528f1cad4d5233d8d1a2614991d3e467afdce0d6b87abf6a90ad60766c-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "30% "
    }
  ]
}
[/block]


[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/a42f7f588f98e22b1d71b0854e79d1b46d8791997ca61d3d5c841f91d7f6d166-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "3px"
    }
  ]
}
[/block]


[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/5559fa8da3ed5ab47eccfc178d9d0a9a3f5c87ed11d042db9eefb6fbe7241e24-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "3px"
    }
  ]
}
[/block]


[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/6efd5d95437b02243c53c50bda7138713d6788d21767a89d0145037835ecc58d-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "40% "
    }
  ]
}
[/block]