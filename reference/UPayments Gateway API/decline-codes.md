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
      <th style={{ textAlign: "left" }}>
        Code
      </th>

      <th style={{ textAlign: "left" }}>
        Response Text
      </th>

      <th style={{ textAlign: "left" }}>
        Result
      </th>

      <th style={{ textAlign: "left" }}>
        Explanation
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ textAlign: "left" }}>
        00
      </td>

      <td style={{ textAlign: "left" }}>
        Transaction Approved
      </td>

      <td style={{ textAlign: "left" }}>
        Successful
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        01
      </td>

      <td style={{ textAlign: "left" }}>
        Refer to Issuer
      </td>

      <td style={{ textAlign: "left" }}>
        Refer to Issuer
      </td>

      <td style={{ textAlign: "left" }}>
        Refer to Issuer	Fail	The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        02
      </td>

      <td style={{ textAlign: "left" }}>
        Refer to Issuer, special
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        03
      </td>

      <td style={{ textAlign: "left" }}>
        No Merchant
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The Merchant ID is invalid, you should contact your Bank and ensure you have provided the correct Merchant Account Number.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        04
      </td>

      <td style={{ textAlign: "left" }}>
        Pick Up Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        Pick Up Card	Fail	The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen). The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        05
      </td>

      <td style={{ textAlign: "left" }}>
        Do Not Honour
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the credit card number has failed a security check, or the funds have been frozen or depleted.  
        The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        06
      </td>

      <td style={{ textAlign: "left" }}>
        Error
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as there is a problem with the credit card number. The customer should contact their  
        bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        07
      </td>

      <td style={{ textAlign: "left" }}>
        Pick Up Card, Special
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        08
      </td>

      <td style={{ textAlign: "left" }}>
        Honor With Identification
      </td>

      <td style={{ textAlign: "left" }}>
        Successful
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction was successful. Some Banks use this code instead of ‘00’.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        09
      </td>

      <td style={{ textAlign: "left" }}>
        Request In Progress
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        10
      </td>

      <td style={{ textAlign: "left" }}>
        Approved For Partial Amount
      </td>

      <td style={{ textAlign: "left" }}>
        Successful
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        11
      </td>

      <td style={{ textAlign: "left" }}>
        Approved, VIP
      </td>

      <td style={{ textAlign: "left" }}>
        Successful
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction was successful. (This code is not used in Australia.)
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        12
      </td>

      <td style={{ textAlign: "left" }}>
        Invalid Transaction
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction because of an invalid format or field. Check the transaction information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        13
      </td>

      <td style={{ textAlign: "left" }}>
        Invalid Amount
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        An invalid character (e.g. a dollar sign or a space) may be being passed to the gateway. Check your website’s code.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        14
      </td>

      <td style={{ textAlign: "left" }}>
        Invalid Card Number
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the Credit Card number does not exist. Check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        15
      </td>

      <td style={{ textAlign: "left" }}>
        No Issuer
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) does not exist. Check the credit card  
        information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        16
      </td>

      <td style={{ textAlign: "left" }}>
        Approved, Update Track 3
      </td>

      <td style={{ textAlign: "left" }}>
        Successful
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction was successful.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        19
      </td>

      <td style={{ textAlign: "left" }}>
        Re-enter Last Transaction
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The transaction has not been processed and the customer should attempt to process the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        21
      </td>

      <td style={{ textAlign: "left" }}>
        No Action Taken
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has indicated there is a problem with the credit card number. The customer should contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        22
      </td>

      <td style={{ textAlign: "left" }}>
        Suspected Malfunction
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) cannot be contacted during the transaction. The customer should check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        23
      </td>

      <td style={{ textAlign: "left" }}>
        Unacceptable Transaction Fee
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        An unspecified error has occurred.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        25
      </td>

      <td style={{ textAlign: "left" }}>
        Unable to Locate Record On File
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) does not recognise the credit card details. The customer should check the credit card information and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        30
      </td>

      <td style={{ textAlign: "left" }}>
        Format Error
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) does not recognise the transaction details. The customer should check the transaction information and try processing the transaction again. Usually due to an incorrect TID.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        31
      </td>

      <td style={{ textAlign: "left" }}>
        Bank Not Supported By Switch
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as it does not allow transactions originating through mail /telephone, fax, email or Internet orders. This error is associated customers attempting to use a Discover Card. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        33
      </td>

      <td style={{ textAlign: "left" }}>
        Expired Card, Capture
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as Credit Card has expired or the date is incorrect. Check the expiry date in the transaction and try processing the transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        34
      </td>

      <td style={{ textAlign: "left" }}>
        Suspected Fraud, Retain Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as there is a suspected fraud on this Credit Card number.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        35
      </td>

      <td style={{ textAlign: "left" }}>
        Card Acceptor, Contact Acquirer, Retain Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction and requested that the customer’s credit card be retained (card reported lost or stolen). The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        36
      </td>

      <td style={{ textAlign: "left" }}>
        Restricted Card, Retain Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction and requested that the customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        37
      </td>

      <td style={{ textAlign: "left" }}>
        Contact Acquirer Security Department, Retain Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction and requested that your customer’s credit card be retained. (card reported lost or stolen) The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        38
      </td>

      <td style={{ textAlign: "left" }}>
        PIN Tries Exceeded, Capture
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the customer has entered the incorrect PIN three times. The customer’s bank (Card Issuer) has requested you retain the credit card. The customer should use an alternate credit card and contact their bank.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        39
      </td>

      <td style={{ textAlign: "left" }}>
        No Credit Account
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the Credit Card number used is not a credit account. The customer should use an alternate credit  
        card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        40
      </td>

      <td style={{ textAlign: "left" }}>
        Function Not Supported
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as it does not allow this type of transaction. The customer should use an alternate credit  
        card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        41
      </td>

      <td style={{ textAlign: "left" }}>
        Lost Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the card has been reported lost. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        42
      </td>

      <td style={{ textAlign: "left" }}>
        No Universal Account
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the account type selected is not valid for this credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        43
      </td>

      <td style={{ textAlign: "left" }}>
        Stolen Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the card has been reported stolen. The customer should use an alternate credit  
        card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        44
      </td>

      <td style={{ textAlign: "left" }}>
        No Investment Account
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the account type selected is not valid for this credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        51
      </td>

      <td style={{ textAlign: "left" }}>
        Insufficient Funds
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card does not have sufficient funds. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        52
      </td>

      <td style={{ textAlign: "left" }}>
        No Cheque Account
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card number is associated to a cheque account that does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        53
      </td>

      <td style={{ textAlign: "left" }}>
        No Savings Account
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card number is associated to a savings account that does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        54
      </td>

      <td style={{ textAlign: "left" }}>
        Expired Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the credit card appears to have expired. The customer should check the expiry date  
        entered and try again, or use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        55
      </td>

      <td style={{ textAlign: "left" }}>
        Incorrect PIN
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (Card Issuer) has declined the transaction as the customer has entered an incorrect PIN. The customer should re-enter their PIN, otherwise use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        56
      </td>

      <td style={{ textAlign: "left" }}>
        No Card Record
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The Customer’s bank has declined the transaction as the credit card number does not exist. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        57
      </td>

      <td style={{ textAlign: "left" }}>
        Function Not Permitted to Cardholder
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The Customer’s bank has declined the transaction as this credit card cannot be used for this type of transaction. The customer should use an alternate  
        credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        58
      </td>

      <td style={{ textAlign: "left" }}>
        Function Not Permitted to Terminal
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The Customer’s bank has declined the transaction as this credit card cannot be used for this type of transaction. This may be associated with a test credit card number. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        59
      </td>

      <td style={{ textAlign: "left" }}>
        Suspected Fraud
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined this transaction as the credit card appears to be fraudulent.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        60
      </td>

      <td style={{ textAlign: "left" }}>
        Acceptor Contact Acquirer
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank (card issuer) has declined the transaction. The customer should contact their bank and retry the transaction.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        61
      </td>

      <td style={{ textAlign: "left" }}>
        Exceeds Withdrawal Limit
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as it will exceed the customer’s card limit. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        62
      </td>

      <td style={{ textAlign: "left" }}>
        Restricted Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the credit card has some restrictions. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        63
      </td>

      <td style={{ textAlign: "left" }}>
        Security Violation
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        64
      </td>

      <td style={{ textAlign: "left" }}>
        Original Amount Incorrect
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction due to the amount attempting to be processed. The customer should check the transaction amount and try again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        65
      </td>

      <td style={{ textAlign: "left" }}>
        Exceeds withdrawal
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the customer has exceeded the withdrawal frequency limit. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        66
      </td>

      <td style={{ textAlign: "left" }}>
        Acceptor Contact Acquirer, Security
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction and request the Merchant to contact the bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        67
      </td>

      <td style={{ textAlign: "left" }}>
        Capture Card
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the card is suspected to be counterfeit. The customer’s bank (Card Issuer) has requested that your customer’s credit card be retained. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        72
      </td>

      <td style={{ textAlign: "left" }}>
        UNSPECIFIED_FAILURE
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        System Failure/System Error: A temporary inability of the bank's system to process the request.

        Restricted/Blacklisted Card: The card is on a Negative File or has severe restrictions.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        75
      </td>

      <td style={{ textAlign: "left" }}>
        PIN Tries Exceeded
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the customer has entered the incorrect PIN more than three times. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        79
      </td>

      <td style={{ textAlign: "left" }}>
        Life Cycle
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The "Life cycle" code indicates that the card is in a state that prevents the transaction from being approved. This typically means there is an issue with the card data itself or its status within the Mastercard network, rather than a simple "insufficient funds" or "Do Not Honor."
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        82
      </td>

      <td style={{ textAlign: "left" }}>
        CVV Validation Error
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as the CVV is incorrect. The customer should check the CVV details and try again. If not successful, the customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        90
      </td>

      <td style={{ textAlign: "left" }}>
        Cutoff In Progress
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank is temporarily not able to process this customer’s credit card. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        91
      </td>

      <td style={{ textAlign: "left" }}>
        Card Issuer Unavailable
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank is unable to be contacted to authorise the transaction. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        92
      </td>

      <td style={{ textAlign: "left" }}>
        Unable To Route Transaction
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank cannot be found for routing. This response code is often returned when the customer is using a test credit card number. The customer should attempt to process this transaction again.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        93
      </td>

      <td style={{ textAlign: "left" }}>
        Cannot Complete, Violation Of The Law
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction and request the customer to contact their bank. The customer should use an alternate credit card.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        94
      </td>

      <td style={{ textAlign: "left" }}>
        Duplicate Transaction
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
        The customer’s bank has declined the transaction as this  
        transaction appears to be a duplicate transmission. No action required.
      </td>
    </tr>

    <tr>
      <td style={{ textAlign: "left" }}>
        96
      </td>

      <td style={{ textAlign: "left" }}>
        System Error
      </td>

      <td style={{ textAlign: "left" }}>
        Fail
      </td>

      <td style={{ textAlign: "left" }}>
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

<br />
