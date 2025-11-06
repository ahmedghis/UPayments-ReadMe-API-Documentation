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

<HTMLBlock>{`
<table>
	<tbody><tr style="background-color:lightgray">
		<td><b>Card Type</b></td>
		<td><b>Card Number</b></td>
		<td><b>Expiry Date</b></td>
		<td><b>CVC</b></td>
		<td><b>Result</b></td>
	</tr>
	<tr>
		<td rowspan="2"><b>Knet</b></td>
		<td>8888880000000001</td>
		<td>09/30</td>
		<td rowspan="2">Any 4 digit</td>
		<td>Captured</td>
	</tr>
	<tr>
		<td>8888880000000001</td>
		<td>Any</td>
		<td>Not Captured</td>
	</tr>

</tbody>
</table>

<table xmlns="http://www.w3.org/1999/xhtml" border="0.5px" bordercolor="#ccc" bgcolor="#fff">
  <tr xmlns="http://www.w3.org/1999/xhtml" style="background-color: lightgray;">
    <th width="153" class="hide" scope="col">Card Type</th>
    <th width="204" scope="col">Card Number</th>
    <th width="119" scope="col">3-D Secure Enrolled</th>
  </tr>
   <tr>
    <th rowspan="4" class="left" scope="row"><div>Mastercard</div></th>
    <td>5123450000000008</td>
    <td>Y</td>
  </tr>
   <tr>
     <td>2223000000000007</td>
     <td>Y</td>
   </tr>  
   <tr>
     <td>5111111111111118</td>
     <td>N</td>
   </tr>
  <tr>
     <td>2223000000000023</td>
     <td>N</td>
   </tr>
</table>

<table xmlns="http://www.w3.org/1999/xhtml" border="0.5px" bordercolor="#ccc" bgcolor="#fff">
  <tr style="background-color: lightgray;">
    <th scope="col" class="hide">Expiry Date</th>
    <th scope="col">Transaction Response Gateway Code</th>
  </tr>
   <tr>
    <th scope="row" class="left"><div>01 / 39</div></th>
    <td>APPROVED</td>
  </tr>
   <tr>
    <th scope="row" class="left"><div>05 / 39</div></th>
    <td>DECLINED  </td>
  </tr>
   <tr>
    <th scope="row" class="left"><div>04 / 27</div></th>
    <td>EXPIRED_CARD</td>
  </tr>
   <tr>
    <th scope="row" class="left"><div>08 / 28</div></th>
    <td>TIMED_OUT</td>
  </tr>
   <tr>
     <th scope="row" class="left">01 / 37</th>
     <td>ACQUIRER_SYSTEM_ERROR</td>
   </tr>
   <tr>
     <th scope="row" class="left">02 / 37</th>
     <td>UNSPECIFIED_FAILURE</td>
   </tr>
   <tr>
     <th scope="row" class="left">05 / 37</th>
     <td>UNKNOWN</td>
   </tr>
</table>
<table xmlns="http://www.w3.org/1999/xhtml" border="0.5px" bordercolor="#ccc" bgcolor="#fff">
  <tr style="background-color: lightgray;">
    <th scope="col" class="hide">CSC/CVV</th>
    <th scope="col">CSC/CVV Response Gateway  Code</th>
  </tr>
   <tr>
    <th scope="row" class="left"><div>100</div></th>
    <td>MATCH</td>
  </tr>
   <tr>
    <th scope="row" class="left"><div>101</div></th>
    <td>NOT_PROCESSED  </td>
  </tr>
   <tr>
    <th scope="row" class="left"><div>102</div></th>
    <td>NO_MATCH</td>
  </tr>
</table>
`}</HTMLBlock>

By using these test cards, you can perform virtual transactions and verify that your payment processing is working correctly. 

This is a crucial step in ensuring a smooth and successful launch of your website or app.

> 🚧 Note
>
> Test cards are compatible exclusively with KNET and Credit Cards and are not supported by Apple Pay, Samsung Pay, or Google Pay.
