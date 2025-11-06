---
title: Test Mode
excerpt: Use our Sandbox to try out test payments
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Sandbox Mode

UPayments provide you a Sandbox mode which enables you to try out your integration. 

Sandbox Mode facilitates integration testing without initiating real charges or payments. It serves as a testing environment that mimics the creation of genuine objects, eliminating the potential impact on actual transactions or the transfer of real funds

<br />

> 📘 Test API Keys (Bearer Token)
> 
> - [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API :  **jtest123**
> 
> (or)
> 
> - [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **e66a94d579cf75fba327ff716ad68c53aae11528**
> 
> Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

## Quick Test Video

Test sending Post requests from **UPayments Developers Documentation** directly.

[block:embed]
{
  "html": "<iframe class=\"embedly-embed\" src=\"//cdn.embedly.com/widgets/media.html?src=https%3A%2F%2Fwww.youtube.com%2Fembed%2FgRfzJhYgBcw%3Ffeature%3Doembed&display_name=YouTube&url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DgRfzJhYgBcw&image=https%3A%2F%2Fi.ytimg.com%2Fvi%2FgRfzJhYgBcw%2Fhqdefault.jpg&key=7788cb384c9f4d5dbbdbeffd9fe4b92f&type=text%2Fhtml&schema=youtube\" width=\"854\" height=\"480\" scrolling=\"no\" title=\"YouTube embed\" frameborder=\"0\" allow=\"autoplay; fullscreen; encrypted-media; picture-in-picture;\" allowfullscreen=\"true\"></iframe>",
  "url": "https://www.youtube.com/watch?v=gRfzJhYgBcw",
  "title": "UPayments - UInterface V2 Sandbox Testing Tutorial",
  "favicon": "https://www.google.com/favicon.ico",
  "image": "https://i.ytimg.com/vi/gRfzJhYgBcw/hqdefault.jpg",
  "provider": "youtube.com",
  "href": "https://www.youtube.com/watch?v=gRfzJhYgBcw",
  "typeOfEmbed": "youtube"
}
[/block]


## Postman Test Video

Postman is an API platform for building and using APIs. 

You can test sending Post requests from Postman.

[block:embed]
{
  "html": "<iframe class=\"embedly-embed\" src=\"//cdn.embedly.com/widgets/media.html?src=https%3A%2F%2Fwww.youtube.com%2Fembed%2FdCeQYIc4ui4%3Ffeature%3Doembed&display_name=YouTube&url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DdCeQYIc4ui4&image=https%3A%2F%2Fi.ytimg.com%2Fvi%2FdCeQYIc4ui4%2Fhqdefault.jpg&key=7788cb384c9f4d5dbbdbeffd9fe4b92f&type=text%2Fhtml&schema=youtube\" width=\"854\" height=\"480\" scrolling=\"no\" title=\"YouTube embed\" frameborder=\"0\" allow=\"autoplay; fullscreen; encrypted-media; picture-in-picture;\" allowfullscreen=\"true\"></iframe>",
  "url": "https://www.youtube.com/watch?v=dCeQYIc4ui4",
  "title": "UPayments Dev. Docs. Creating a test payment request using Postman",
  "favicon": "https://www.google.com/favicon.ico",
  "image": "https://i.ytimg.com/vi/dCeQYIc4ui4/hqdefault.jpg",
  "provider": "youtube.com",
  "href": "https://www.youtube.com/watch?v=dCeQYIc4ui4",
  "typeOfEmbed": "youtube"
}
[/block]


## Try it yourself from Postman

To get started with test payments (from Postman), follow the below steps 

Endpoint to create a payment request: `https://sandboxapi.upayments.com/api/v1/charge`

1. In the **Header** add **Accept:application/json**
2. Go to **Authorization **-> Pass the API Token in '**Bearer Token**' 

<br />

> 📘 Test API Keys (Bearer Token)
> 
> - Non-whitelabeled API :  **jtest123**
> - Whitelabeled API: **e66a94d579cf75fba327ff716ad68c53aae11528**

<br />

3. In the **Body**, copy and paste the sample code from '[Create a payment request](https://developers.upayments.com/reference/addcharge)' page using the copy icon. If the sample code works fine, replace the it with your own code or request to generate a new payment request.

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/ab5d21a-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "50% ",
      "border": true
    }
  ]
}
[/block]


If the sample code works fine, replace the it with your own code or request to generate a new payment request.

> 📘 Production API Keys
> 
> Contact [support@upayments.com](support@upayments.com) or [+965 1809888](https://wa.me/9651809888) for the Production API keys (Bearer Token),

**Passing Non Whitelabel API Token**

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/3eb833f-image.png",
        null,
        "Passing non-whitelabel API token "
      ],
      "align": "center",
      "sizing": "75% ",
      "caption": "Passing non-whitelabel API token "
    }
  ]
}
[/block]


**Response**

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/86caa9d-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "75% "
    }
  ]
}
[/block]


Non-whitelabel API page shows the below page with all enabled Payment Methods

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/c81a4d5-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "50% "
    }
  ]
}
[/block]


## **White labeled API **

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/eca8923-image.png",
        null,
        "Passing Whitelabel API Token"
      ],
      "align": "center",
      "sizing": "75% ",
      "caption": "Passing Whitelabel API Token"
    }
  ]
}
[/block]


**Response**

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/d7d8385-image.png",
        null,
        "Response when passing Whitelabel API Token (with payment gateway.src = knet)"
      ],
      "align": "center",
      "sizing": "75% ",
      "caption": "Response when passing Whitelabel API Token (with payment gateway.src = knet)"
    }
  ]
}
[/block]


Whitelabeled API allows you to host the payment methods of your choice on your own checkout page.

[block:image]
{
  "images": [
    {
      "image": [
        "https://files.readme.io/3717153-image.png",
        null,
        ""
      ],
      "align": "center",
      "sizing": "50% "
    }
  ]
}
[/block]


## How to use Test cards

Test Cards will work only with Test API credentials and will not work with Production API credentials. 

Test transactions can be made using the Test Cards found in this [link](https://developers.upayments.com/reference/test-cards)

> 🚧 Note
> 
> Test cards are compatible exclusively with KNET and Credit Cards and are not supported by Apple Pay, Samsung Pay, or Google Pay.

To verify the  your integration, simulate transactions in test mode using specific values without any real transactions before moving to Production.

> 📘 Further enquiries:
> 
> In case of any further technical queries, email us at [api.support@upayments.com](mailto:api.support@upayments.com)