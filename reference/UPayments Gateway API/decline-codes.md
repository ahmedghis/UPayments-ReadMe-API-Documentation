---
title: Decline codes and Error handling
excerpt: >-
  A decline code denotes the reason behind a card transaction being declined. 
  It is usually originated from the issuing bank, payment processor, or credit
  card networks
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
<Table align={["left","left","left","left"]}>
  <thead>
    <tr>
      <th>
        Code
      </th>

      <th>
        Response Text
      </th>

      <th>
        Result
      </th>

      <th>
        Explanation
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        00
      </td>

      <td>
        Transaction Approved
      </td>

      <td>
        Successful
      </td>

      <td>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td>
        01
      </td>

      <td>
        Refer to Issuer
      </td>

      <td>
        Refer to Issuer
      </td>

      <td>
        Refer to Issuer	Fail	The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        02
      </td>

      <td>
        Refer to Issuer, special
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        03
      </td>

      <td>
        No Merchant
      </td>

      <td>
        Fail
      </td>

      <td>
        The Merchant ID is invalid, you should contact your Bank and ensure you have provided the correct Merchant Account Number.
      </td>
    </tr>

    <tr>
      <td>
        04
      </td>

      <td>
        Pick Up Card
      </td>

      <td>
        Fail
      </td>

      <td>
        Pick Up Card	Fail	The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen). The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        05
      </td>

      <td>
        Do Not Honour
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the card number has failed a security check, or the funds have been frozen or depleted.<br />The customer should use an alternate card.<br />We recommend that the affected cardholders contact their respective card issuers for further clarification regarding the declines.
      </td>
    </tr>

    <tr>
      <td>
        06
      </td>

      <td>
        Error
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as there is a problem with the credit card number. The customer should contact their<br />bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        07
      </td>

      <td>
        Pick Up Card, Special
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        08
      </td>

      <td>
        Honor With Identification
      </td>

      <td>
        Successful
      </td>

      <td>
        The transaction was successful. Some Banks use this code instead of ‘00’.
      </td>
    </tr>

    <tr>
      <td>
        09
      </td>

      <td>
        Request In Progress
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        10
      </td>

      <td>
        Approved For Partial Amount
      </td>

      <td>
        Successful
      </td>

      <td>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td>
        11
      </td>

      <td>
        Approved, VIP
      </td>

      <td>
        Successful
      </td>

      <td>
        The transaction was successful. (This code is not used in Australia.)
      </td>
    </tr>

    <tr>
      <td>
        12
      </td>

      <td>
        Invalid Transaction
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction because of an invalid format or field. Check the transaction information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        13
      </td>

      <td>
        Invalid Amount
      </td>

      <td>
        Fail
      </td>

      <td>
        An invalid character (e.g. a dollar sign or a space) may be being passed to the gateway. Check your website’s code.
      </td>
    </tr>

    <tr>
      <td>
        14
      </td>

      <td>
        Invalid Card Number
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the Credit Card number does not exist. Check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        15
      </td>

      <td>
        No Issuer
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) does not exist. Check the credit card<br />information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        16
      </td>

      <td>
        Approved, Update Track 3
      </td>

      <td>
        Successful
      </td>

      <td>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td>
        19
      </td>

      <td>
        Re-enter Last Transaction
      </td>

      <td>
        Fail
      </td>

      <td>
        The transaction has not been processed and the customer should attempt to process the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        21
      </td>

      <td>
        No Action Taken
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        22
      </td>

      <td>
        Suspected Malfunction
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) cannot be contacted during the transaction. The customer should check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        23
      </td>

      <td>
        Unacceptable Transaction Fee
      </td>

      <td>
        Fail
      </td>

      <td>
        An unspecified error has occurred.
      </td>
    </tr>

    <tr>
      <td>
        25
      </td>

      <td>
        Unable to Locate Record On File
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) does not recognise the credit card details. The customer should check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        30
      </td>

      <td>
        Format Error
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) does not recognise the transaction details. The customer should check the transaction information and try processing the transaction again. Usually due to an incorrect TID.
      </td>
    </tr>

    <tr>
      <td>
        31
      </td>

      <td>
        Bank Not Supported By Switch
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as it does not allow transactions originating through mail /telephone, fax, email or Internet orders. This error is associated customers attempting to use a Discover Card. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        33
      </td>

      <td>
        Expired Card, Capture
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as Credit Card has expired or the date is incorrect. Check the expiry date in the transaction and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td>
        34
      </td>

      <td>
        Suspected Fraud, Retain Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as there is a suspected fraud on this Credit Card number.
      </td>
    </tr>

    <tr>
      <td>
        35
      </td>

      <td>
        Card Acceptor, Contact Acquirer, Retain Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction and requested that the customer’s credit card be retained (card reported lost or stolen). The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        36
      </td>

      <td>
        Restricted Card, Retain Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction and requested that the customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        37
      </td>

      <td>
        Contact Acquirer Security Department, Retain Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        38
      </td>

      <td>
        PIN Tries Exceeded, Capture
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the customer has entered the incorrect PIN three times. The customer’s bank (Card Issuer) has requested you retain the credit card. The customer should use an alternate credit card and contact their bank.
      </td>
    </tr>

    <tr>
      <td>
        39
      </td>

      <td>
        No Credit Account
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the Credit Card number used is not a credit account. The customer should use an alternate credit<br />card.
      </td>
    </tr>

    <tr>
      <td>
        40
      </td>

      <td>
        Function Not Supported
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as it does not allow this type of transaction. The customer should use an alternate credit<br />card.
      </td>
    </tr>

    <tr>
      <td>
        41
      </td>

      <td>
        Lost Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the card has been reported lost. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        42
      </td>

      <td>
        No Universal Account
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the account type selected is not valid for this credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        43
      </td>

      <td>
        Stolen Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the card has been reported stolen. The customer should use an alternate credit<br />card.
      </td>
    </tr>

    <tr>
      <td>
        44
      </td>

      <td>
        No Investment Account
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the account type selected is not valid for this credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        51
      </td>

      <td>
        Insufficient Funds
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card does not have sufficient funds. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        52
      </td>

      <td>
        No Cheque Account
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card number is associated to a cheque account that does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        53
      </td>

      <td>
        No Savings Account
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card number is associated to a savings account that does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        54
      </td>

      <td>
        Expired Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card appears to have expired. The customer should check the expiry date<br />entered and try again, or use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        55
      </td>

      <td>
        Incorrect PIN
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (Card Issuer) has declined the transaction as the customer has entered an incorrect PIN. The customer should re-enter their PIN, otherwise use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        56
      </td>

      <td>
        No Card Record
      </td>

      <td>
        Fail
      </td>

      <td>
        The Customer’s bank has declined the transaction as the credit card number does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        57
      </td>

      <td>
        Function Not Permitted to Cardholder
      </td>

      <td>
        Fail
      </td>

      <td>
        The Customer’s bank has declined the transaction as this credit card cannot be used for this type of transaction. The customer should use an alternate<br />credit card.
      </td>
    </tr>

    <tr>
      <td>
        58
      </td>

      <td>
        Function Not Permitted to Terminal
      </td>

      <td>
        Fail
      </td>

      <td>
        The Customer’s bank has declined the transaction as this credit card cannot be used for this type of transaction. This may be associated with a test credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        59
      </td>

      <td>
        Suspected Fraud
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined this transaction as the credit card appears to be fraudulent.
      </td>
    </tr>

    <tr>
      <td>
        60
      </td>

      <td>
        Acceptor Contact Acquirer
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank (card issuer) has declined the transaction. The customer should contact their bank and retry the transaction.
      </td>
    </tr>

    <tr>
      <td>
        61
      </td>

      <td>
        Exceeds Withdrawal Limit
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as it will exceed the customer’s card limit. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        62
      </td>

      <td>
        Restricted Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the credit card has some restrictions. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        63
      </td>

      <td>
        Security Violation
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        64
      </td>

      <td>
        Original Amount Incorrect
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction due to the amount attempting to be processed. The customer should check the transaction amount and try again.
      </td>
    </tr>

    <tr>
      <td>
        65
      </td>

      <td>
        Exceeds withdrawal
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the customer has exceeded the withdrawal frequency limit. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        66
      </td>

      <td>
        Acceptor Contact Acquirer, Security
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction and request the Merchant to contact the bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        67
      </td>

      <td>
        Capture Card
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the card is suspected to be counterfeit. The customer’s bank (Card Issuer) has requested that your customer’s credit card be retained. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        72
      </td>

      <td>
        UNSPECIFIED_FAILURE
      </td>

      <td>
        Fail
      </td>

      <td>
        System Failure/System Error: A temporary inability of the bank's system to process the request.

        Restricted/Blacklisted Card: The card is on a Negative File or has severe restrictions.
      </td>
    </tr>

    <tr>
      <td>
        75
      </td>

      <td>
        PIN Tries Exceeded
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the customer has entered the incorrect PIN more than three times. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        79
      </td>

      <td>
        Life Cycle
      </td>

      <td>
        Fail
      </td>

      <td>
        The "Life cycle" code indicates that the card is in a state that prevents the transaction from being approved. This typically means there is an issue with the card data itself or its status within the Mastercard network, rather than a simple "insufficient funds" or "Do Not Honor."
      </td>
    </tr>

    <tr>
      <td>
        82
      </td>

      <td>
        CVV Validation Error
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as the CVV is incorrect. The customer should check the CVV details and try again. If not successful, the customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        90
      </td>

      <td>
        Cutoff In Progress
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank is temporarily not able to process this customer’s credit card. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td>
        91
      </td>

      <td>
        Card Issuer Unavailable
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank is unable to be contacted to authorise the transaction. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td>
        92
      </td>

      <td>
        Unable To Route Transaction
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank cannot be found for routing. This response code is often returned when the customer is using a test credit card number. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td>
        93
      </td>

      <td>
        Cannot Complete, Violation Of The Law
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction and request the customer to contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td>
        94
      </td>

      <td>
        Duplicate Transaction
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank has declined the transaction as this<br />transaction appears to be a duplicate transmission. No action required.
      </td>
    </tr>

    <tr>
      <td>
        96
      </td>

      <td>
        System Error
      </td>

      <td>
        Fail
      </td>

      <td>
        The customer’s bank was not able to process the transaction. The customer should attempt to process this transaction again.
      </td>
    </tr>
  </tbody>
</Table>

## **Error Handling**

Common errors faced while creating a payment request or while initiating the transaction.

| Response Text                                                     | Explanation                                                                                                                                                                                                                                          |
| :---------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Merchant Daily Limit Exceeded                                     | Complete you UPayments "Know your Customer" (KYC) process by uploading all mandatory Business documents                                                                                                                                              |
| Not a valid API request                                           | The API Key is incorrect. Use test API Keys in [Sandbox ](https://developers.upayments.com/reference/test-environment-details)mode and Live keys (non-encrypted) in Production. Also ensure that the request is being sent to the latest API version |
| Unauthorized access                                               | Pass the correct API Key (Bearer Token) provided for your Production environment or Sandbox environment                                                                                                                                              |
| You are not white label user. To enable please contact to support | Contact your UPayments Account Manager to enable Whitelabeled API feature                                                                                                                                                                            |
| Transaction not found                                             | Incorrrect `track_id `was passed while trying to fetch payment status                                                                                                                                                                                |

<br />

## **Payment Restrictions**

Due to regulatory and risk factors, UPayments imposes payment restrictions based on the cardholder's country and the issuing bank's location.

**🌍 Restricted Cardholder Countries**

Transactions originating from cardholders in the following countries will be explicitly blocked at the point of initiation:

* Afghanistan
* Bangladesh
* Belarus
* Bolivia
* Brazil
* Chile
* China
* Colombia
* Czech Republic
* Hong Kong
* Indonesia
* Iran
* Jordan
* Korea
* Poland
* Russia
* Seychelles
* Thailand
* Venezuela
* Vietnam
* Yemen

<br />

**🏦 Restricted Issuing Bank Locations**

Payments will be blocked if the location of the bank issuing the payment card is in Europe or North America.

| Region        | Affected (Bank Location)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| :------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Europe        | All countries within the European continent (including Albania, Andorra, Austria, Belarus, Belgium, Bosnia and Herzegovina, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Georgia, Germany, Gibraltar (UK), Greece, Hungary, Iceland, Ireland, Italy, Kosovo, Latvia, Liechtenstein, Lithuania, Luxembourg, Macedonia, Malta, Moldova, Monaco, Montenegro, Netherlands, Norway, Poland, Portugal, Romania, Russia, San Marino, Serbia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Turkey, Ukraine, United Kingdom, Vatican City). |
| North America | All countries within the North American continent (including the US, Canada, and Mexico).                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

<Callout icon="📘" theme="info">
  **Developer Note:** Implement a client-side block where possible to prevent transactions from these regions from reaching the API, reducing unnecessary decline rates.
</Callout>
