---
title: Testing Guide
excerpt: Test your integration in the sandbox before going live.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---

Test your integration in the sandbox (`https://sandboxapi.upayments.com/api/v1`) before you go live. No real money moves in the sandbox.

| Page | What you'll find |
| :--- | :--------------- |
| [Testing Your Integration](https://developers.upayments.com/reference/testing-your-integration) | Every test scenario: success, failure, pending, cancel, expiry, webhooks, timeouts, duplicates and authentication failures. |
| [Test Mode](https://developers.upayments.com/reference/test-environment-details) | Sandbox details and test API keys. |
| [Test Cards](https://developers.upayments.com/reference/test-cards) | Test card details for each payment option. |

When your tests pass, switch to your live API key and the production URL `https://uapi.upayments.com/api/v1`.
