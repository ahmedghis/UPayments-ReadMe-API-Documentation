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
> * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API :  **jtest123**
>
> (or)
>
> * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **e66a94d579cf75fba327ff716ad68c53aae11528**
>
> Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

## Quick Test Video

Test sending Post requests from **UPayments Developers Documentation** directly.

<Embed url="https://www.youtube.com/watch?v=gRfzJhYgBcw" title="UPayments - UInterface V2 Sandbox Testing Tutorial" favicon="https://www.google.com/favicon.ico" image="https://i.ytimg.com/vi/gRfzJhYgBcw/hqdefault.jpg" provider="youtube.com" href="https://www.youtube.com/watch?v=gRfzJhYgBcw" typeOfEmbed="youtube" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FgRfzJhYgBcw%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DgRfzJhYgBcw%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FgRfzJhYgBcw%252Fhqdefault.jpg%26key%3D7788cb384c9f4d5dbbdbeffd9fe4b92f%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%3B%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

## Postman Test Video

Postman is an API platform for building and using APIs. 

You can test sending Post requests from Postman.

<Embed url="https://www.youtube.com/watch?v=dCeQYIc4ui4" title="UPayments Dev. Docs. Creating a test payment request using Postman" favicon="https://www.google.com/favicon.ico" image="https://i.ytimg.com/vi/dCeQYIc4ui4/hqdefault.jpg" provider="youtube.com" href="https://www.youtube.com/watch?v=dCeQYIc4ui4" typeOfEmbed="youtube" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FdCeQYIc4ui4%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DdCeQYIc4ui4%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FdCeQYIc4ui4%252Fhqdefault.jpg%26key%3D7788cb384c9f4d5dbbdbeffd9fe4b92f%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%3B%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

## Try it yourself from Postman

To get started with test payments (from Postman), follow the below steps 

Endpoint to create a payment request: `https://sandboxapi.upayments.com/api/v1/charge`

1. In the **Header** add **Accept:application/json**
2. Go to **Authorization** -> Pass the API Token in '**Bearer Token**' 

<br />

> 📘 Test API Keys (Bearer Token)
>
> * Non-whitelabeled API :  **jtest123**
> * Whitelabeled API: **e66a94d579cf75fba327ff716ad68c53aae11528**

<br />

3. In the **Body**, copy and paste the sample code from '[Create a payment request](https://developers.upayments.com/reference/addcharge)' page using the copy icon. If the sample code works fine, replace the it with your own code or request to generate a new payment request.

<Image align="center" className="border" width="50% " border={true} src="https://files.readme.io/ab5d21a-image.png" />

If the sample code works fine, replace the it with your own code or request to generate a new payment request.

> 📘 Production API Keys
>
> Contact [support@upayments.com](support@upayments.com) or [+965 1809888](https://wa.me/9651809888) for the Production API keys (Bearer Token),

**Passing Non Whitelabel API Token**

<Image alt="Passing non-whitelabel API token " align="center" width="75% " src="https://files.readme.io/3eb833f-image.png">
  Passing non-whitelabel API token 
</Image>

**Response**

<Image align="center" width="75% " src="https://files.readme.io/86caa9d-image.png" />

Non-whitelabel API page shows the below page with all enabled Payment Methods

<Image align="center" width="50% " src="https://files.readme.io/c81a4d5-image.png" />

## **White labeled API**

<Image alt="Passing Whitelabel API Token" align="center" width="75% " src="https://files.readme.io/eca8923-image.png">
  Passing Whitelabel API Token
</Image>

**Response**

<Image alt="Response when passing Whitelabel API Token (with payment gateway.src = knet)" align="center" width="75% " src="https://files.readme.io/d7d8385-image.png">
  Response when passing Whitelabel API Token (with payment gateway.src = knet)
</Image>

Whitelabeled API allows you to host the payment methods of your choice on your own checkout page.

<Image align="center" width="50% " src="https://files.readme.io/3717153-image.png" />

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
