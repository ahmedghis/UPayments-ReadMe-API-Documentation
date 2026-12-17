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

UPayments provides you with a Sandbox mode that enables you to try out your integration.

Sandbox Mode facilitates integration testing without initiating real charges or payments. It serves as a testing environment that mimics the creation of genuine objects, eliminating the potential impact on actual transactions or the transfer of real funds

<Callout icon="📘" theme="info">
  ### Test API Keys (Bearer Token)

  * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API: **NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL**

  (or)

  * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T**

  Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

  ### HMAC Secret Key

  For generating the HMAC Signature, use the HMAC Secret Key as explained <Anchor target="_blank" href="https://developers.upayments.com/reference/hmac-authentication">here </Anchor>

  **Secret Key:&#x20;**&#x73;k_test_01a0a4b450b4c4738b586d7f33134d44
</Callout>

## Quick Test Video

Test sending POST requests from **UPayments Developers Documentation** directly.

<Embed title="" typeOfEmbed="youtube" url="https://www.youtube.com/watch?v=gRfzJhYgBcw" href="https://www.youtube.com/watch?v=gRfzJhYgBcw" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FgRfzJhYgBcw%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DgRfzJhYgBcw%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FgRfzJhYgBcw%252Fhqdefault.jpg%26key%3D7788cb384c9f4d5dbbdbeffd9fe4b92f%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%3B%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

## Postman Test Video

Postman is an API platform for building and using APIs.

You can test sending POST requests from Postman.

<Embed title="" typeOfEmbed="youtube" url="https://www.youtube.com/watch?v=dCeQYIc4ui4" href="https://www.youtube.com/watch?v=dCeQYIc4ui4" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FdCeQYIc4ui4%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DdCeQYIc4ui4%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FdCeQYIc4ui4%252Fhqdefault.jpg%26key%3D7788cb384c9f4d5dbbdbeffd9fe4b92f%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%3B%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

## Try it yourself from Postman

To get started with test payments (from Postman), follow the steps below

Endpoint to create a payment request: `https://sandboxapi.upayments.com/api/v1/charge`

1. In the **Headers**, add **Accept: application/json** and **Content-Type: application/json**
2. Go to **Authorization** -> Pass the API Token in '**Bearer Token**'
3. Sign every request with HMAC: add `X-Signature` and `X-Timestamp` headers with empty values, then add the pre-request script from [HMAC Authentication → Testing with Postman](https://developers.upayments.com/reference/hmac-authentication#testing-with-postman). It fills both headers automatically.

<Callout icon="📘" theme="info">
  ### Test API Keys (Bearer Token)

  * [Non-whitelabeled ](https://developers.upayments.com/reference/whitelabel-api)API: **NWty8gdjt79cf756hdtyu6u8jht5ns6gfhgy8hdjL**

  (or)

  * [Whitelabeled](https://developers.upayments.com/reference/whitelabel-api) API: **Wty6udt79cf75fba327ff718jht5ns6gfgst7hsy6T**

  Your API Key is either Non whitelabel or Whitelabel. Both features cannot be used simultaneously with the same API Key

  ### HMAC Secret Key

  For generating the HMAC Signature, use the HMAC Secret Key as explained <Anchor target="_blank" href="https://developers.upayments.com/reference/hmac-authentication">here </Anchor>

  **Secret Key:&#x20;**&#x73;k_test_01a0a4b450b4c4738b586d7f33134d44
</Callout>

4. In the **Body**, copy and paste the sample code from '[Create a payment request](https://developers.upayments.com/reference/addcharge)' page using the copy icon. If the sample code works fine, replace the it with your own code or request to generate a new payment request.


<Image src="https://files.readme.io/ab5d21a-image.png" align="center" width="50% " border={true} />


If the sample code works fine, replace the it with your own code or request to generate a new payment request.

<Callout icon="📘" theme="info">
  ### Production API Keys

  Your production API keys and Secret Key (HMAC) are in the UPayments Dashboard under <Anchor target="_blank" href="https://my.upayments.com/api-service/plans">Payment Gateway Details</Anchor> → **Merchant API Detail**. If you can't see them, contact [support@upayments.com](mailto:support@upayments.com) or [+965 1809888](https://wa.me/9651809888).
</Callout>

**Passing Non Whitelabel API Token**


<Image src="https://files.readme.io/3eb833f-image.png" alt="Passing non-whitelabel API token " align="center" width="75% " />


**Response**


<Image src="https://files.readme.io/86caa9d-image.png" align="center" width="75% " />


Non-whitelabel API page shows the below page with all enabled Payment Methods


<Image src="https://files.readme.io/c81a4d5-image.png" align="center" width="50% " />


## **Whitelabele API**


<Image src="https://files.readme.io/eca8923-image.png" alt="Passing Whitelabel API Token" align="center" width="75% " />


**Response**


<Image src="https://files.readme.io/d7d8385-image.png" alt="Response when passing Whitelabel API Token (with payment gateway.src = knet)" align="center" width="75% " />


Whitelabeled API allows you to host the payment methods of your choice on your own checkout page.


<Image src="https://files.readme.io/3717153-image.png" align="center" width="50% " />


## How to use Test cards

Test Cards will work only with Test API credentials and will not work with Production API credentials.

Test transactions can be made using the Test Cards found at this [link](https://developers.upayments.com/reference/test-cards)

<Callout icon="🚧" theme="warn">
  ### Note

  Test cards are compatible exclusively with KNET and Credit Cards and are not supported by Apple Pay, Samsung Pay, or Google Pay.
</Callout>

To verify your integration, simulate transactions in test mode using specific values without any real transactions before moving to Production.

<Callout icon="📘" theme="info">
  ### Further enquiries:

  In case of any further technical queries, email us at [api.support@upayments.com](mailto:api.support@upayments.com)
</Callout>
