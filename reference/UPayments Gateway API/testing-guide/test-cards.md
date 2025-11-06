---
title: Test Cards
excerpt: Payment Gateways Test Cards Details
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
If you are integrating the UPayments API into your website or mobile app, it's important to test your payment processing to ensure everything is working as expected before going live. 

To do this, you can use the test cards provided by UPayments for each payment option.

Please find below the test card details for the various payment options we offer:

> 🚧 Test Cards Availability
> 
> **Note:** Not all payment gateways provide test cards for use during the development phase. We will keep this list updated as soon as we receive new information.

> 🚧 Knet Availability
> 
> **Note:** Not all countries support the KNET test gateway.

## Test Cards

[block:html]
{
  "html": "<table>\n\t<tbody><tr style=\"background-color:lightgray\">\n\t\t<td><b>Card Type</b></td>\n\t\t<td><b>Card Number</b></td>\n\t\t<td><b>Expiry Date</b></td>\n\t\t<td><b>CVC</b></td>\n\t\t<td><b>Result</b></td>\n\t</tr>\n\t<tr>\n\t\t<td rowspan=\"2\"><b>Knet</b></td>\n\t\t<td>8888880000000001</td>\n\t\t<td>09/30</td>\n\t\t<td rowspan=\"2\">Any 4 digit</td>\n\t\t<td>Captured</td>\n\t</tr>\n\t<tr>\n\t\t<td>8888880000000001</td>\n\t\t<td>Any</td>\n\t\t<td>Not Captured</td>\n\t</tr>\n\n</tbody>\n</table>\n\n<table xmlns=\"http://www.w3.org/1999/xhtml\" border=\"0.5px\" bordercolor=\"#ccc\" bgcolor=\"#fff\">\n  <tr xmlns=\"http://www.w3.org/1999/xhtml\" style=\"background-color: lightgray;\">\n    <th width=\"153\" class=\"hide\" scope=\"col\">Card Type</th>\n    <th width=\"204\" scope=\"col\">Card Number</th>\n    <th width=\"119\" scope=\"col\">3-D Secure Enrolled</th>\n  </tr>\n   <tr>\n    <th rowspan=\"4\" class=\"left\" scope=\"row\"><div>Mastercard</div></th>\n    <td>5123450000000008</td>\n    <td>Y</td>\n  </tr>\n   <tr>\n     <td>2223000000000007</td>\n     <td>Y</td>\n   </tr>  \n   <tr>\n     <td>5111111111111118</td>\n     <td>N</td>\n   </tr>\n  <tr>\n     <td>2223000000000023</td>\n     <td>N</td>\n   </tr>\n</table>\n\n<table xmlns=\"http://www.w3.org/1999/xhtml\" border=\"0.5px\" bordercolor=\"#ccc\" bgcolor=\"#fff\">\n  <tr style=\"background-color: lightgray;\">\n    <th scope=\"col\" class=\"hide\">Expiry Date</th>\n    <th scope=\"col\">Transaction Response Gateway Code</th>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>01 / 39</div></th>\n    <td>APPROVED</td>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>05 / 39</div></th>\n    <td>DECLINED  </td>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>04 / 27</div></th>\n    <td>EXPIRED_CARD</td>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>08 / 28</div></th>\n    <td>TIMED_OUT</td>\n  </tr>\n   <tr>\n     <th scope=\"row\" class=\"left\">01 / 37</th>\n     <td>ACQUIRER_SYSTEM_ERROR</td>\n   </tr>\n   <tr>\n     <th scope=\"row\" class=\"left\">02 / 37</th>\n     <td>UNSPECIFIED_FAILURE</td>\n   </tr>\n   <tr>\n     <th scope=\"row\" class=\"left\">05 / 37</th>\n     <td>UNKNOWN</td>\n   </tr>\n</table>\n<table xmlns=\"http://www.w3.org/1999/xhtml\" border=\"0.5px\" bordercolor=\"#ccc\" bgcolor=\"#fff\">\n  <tr style=\"background-color: lightgray;\">\n    <th scope=\"col\" class=\"hide\">CSC/CVV</th>\n    <th scope=\"col\">CSC/CVV Response Gateway  Code</th>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>100</div></th>\n    <td>MATCH</td>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>101</div></th>\n    <td>NOT_PROCESSED  </td>\n  </tr>\n   <tr>\n    <th scope=\"row\" class=\"left\"><div>102</div></th>\n    <td>NO_MATCH</td>\n  </tr>\n</table>"
}
[/block]


By using these test cards, you can perform virtual transactions and verify that your payment processing is working correctly. 

This is a crucial step in ensuring a smooth and successful launch of your website or app.

> 🚧 Note
> 
> Test cards are compatible exclusively with KNET and Credit Cards and are not supported by Apple Pay, Samsung Pay, or Google Pay.