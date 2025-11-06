---
title: Get deposit status
excerpt: ''
api:
  file: upayment-api-documentation-6.json
  operationId: checkDepositStatus
deprecated: false
hidden: true
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
# Overview

This API is designed for checking the deposit status of a transaction based on the track id received on success payment. However, due to rate limiting, clients are restricted to a maximum of 30 requests per minute. If this limit is exceeded, the client will be blocked from making further requests.

> 📘 Request Header
>
> Add "Authorization": "Bearer \{Token}" to the request header.
