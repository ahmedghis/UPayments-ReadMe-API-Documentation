---
title: HMAC Authentication
excerpt: >-
  HMAC (Hash-based Message Authentication Code) provides an additional layer of
  security by ensuring that API requests are authentic and have not been
  modified during transit. Merchants are required to include a valid digital
  signature with every authenticated request to verify the integrity of the data
deprecated: false
hidden: false
metadata:
  robots: index
---
# How It Works

1. **Build a payload** by concatenating the timestamp, HTTP method, API path, and the raw request body.    
2. **Generate an HMAC SHA-256 hash** using your unique API Secret.    
3. **Base64 encode** the resulting hash to create the signature.    
4. **Send the signature and timestamp** in the request headers along with your standard Bearer token    .    
5. **Validation:** The UPayments API validates the signature against the payload before processing the transaction.

## Prerequisites

To implement HMAC, you must have the following credentials from your UPayments Dashboard:

* Merchant ID   
* API Key
* API Secret Key

<Callout icon="🚧">
  ## Security Warning

  Keep your API Secret strictly confidential. Never expose it in client-side applications (mobile or web frontend)
</Callout>
