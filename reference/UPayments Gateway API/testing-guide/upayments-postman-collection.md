---
title: Postman Collection
excerpt: >-
  Use the UPayments Postman Collection to quickly understand and test our API
  endpoints.
deprecated: false
hidden: false
metadata:
  title: ''
  description: ''
  robots: index
next:
  description: ''
---
## Import UPayments API Postman Collection

1. Open Postman
2. Download and Import:
   1. Download the **Postman Collection** JSON file and save it on your computer [Download here](https://upayments.com/wp-content/uploads/2025/07/API-Documentation.postman_collectionV21.7.25.0.json)
   2. Download the **Postman Environment Variables** JSON file and save it on your computer [Download here](https://upayments.com/wp-content/uploads/2025/07/Sandbox.postman_environment.json)
   3. Select Import in the sidebar, and import both files into Postman
3. An Import Complete message displays in the footer. In the message, select the link icon next to a collection or environment to open the imported element.

Please watch the following video and follow the steps:

<Embed url="https://www.youtube.com/watch?v=-4CNWIPJDgo" href="https://www.youtube.com/watch?v=-4CNWIPJDgo" typeOfEmbed="youtube" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252F-4CNWIPJDgo%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253D-4CNWIPJDgo%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252F-4CNWIPJDgo%252Fhqdefault.jpg%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%3B%20encrypted-media%3B%20picture-in-picture%3B%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" providerUrl="https://www.youtube.com/" providerName="YouTube" />

> 📘 Sandbox Postman Environment Variables
>
> | Variable                 | Value                                                                                |
> | :----------------------- | :----------------------------------------------------------------------------------- |
> | url                      | [https://sandboxapi.upayments.com/api/v1/](https://sandboxapi.upayments.com/api/v1/) |
> | non_whitelabel_api_token | jtest123                                                                             |
> | whitelabel_api_token     | e66a94d579cf75fba327ff716ad68c53aae11528                                             |
> | customerUniqueToken      | 9904917379121                                                                        |

<Anchor label="<img src=&#x22;https://run.pstmn.io/button.svg&#x22; alt=&#x22;Run In Postman&#x22; width=&#x22;128&#x22; height=&#x22;32&#x22; />" target="_blank" href="https://app.getpostman.com/run-collection/45792155-4e971090-12af-49ba-8cab-dfb09d040fb5?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D45792155-4e971090-12af-49ba-8cab-dfb09d040fb5%26entityType%3Dcollection%26workspaceId%3D49f32fbe-fdcb-419c-9354-e97f8d17f46b#?env%5BSandbox%5D=W3sia2V5IjoidXJsIiwidmFsdWUiOiJodHRwczovL3NhbmRib3hhcGkudXBheW1lbnRzLmNvbS9hcGkvdjEvIiwiZW5hYmxlZCI6dHJ1ZSwidHlwZSI6ImRlZmF1bHQiLCJzZXNzaW9uVmFsdWUiOiJodHRwczovL3NhbmRib3hhcGkudXBheW1lbnRzLmNvbS9hcGkvdjEvIiwiY29tcGxldGVTZXNzaW9uVmFsdWUiOiJodHRwczovL3NhbmRib3hhcGkudXBheW1lbnRzLmNvbS9hcGkvdjEvIiwic2Vzc2lvbkluZGV4IjowfSx7ImtleSI6Im5vbl93aGl0ZWxhYmVsX2FwaV90b2tlbiIsInZhbHVlIjoianRlc3QxMjMiLCJlbmFibGVkIjp0cnVlLCJ0eXBlIjoic2VjcmV0Iiwic2Vzc2lvblZhbHVlIjoianRlc3QxMjMiLCJjb21wbGV0ZVNlc3Npb25WYWx1ZSI6Imp0ZXN0MTIzIiwic2Vzc2lvbkluZGV4IjoxfSx7ImtleSI6IndoaXRlbGFiZWxfYXBpX3Rva2VuIiwidmFsdWUiOiJlNjZhOTRkNTc5Y2Y3NWZiYTMyN2ZmNzE2YWQ2OGM1M2FhZTExNTI4IiwiZW5hYmxlZCI6dHJ1ZSwidHlwZSI6InNlY3JldCIsInNlc3Npb25WYWx1ZSI6ImU2NmE5NGQ1NzljZjc1ZmJhMzI3ZmY3MTZhZDY4YzUzYWFlMTE1MjgiLCJjb21wbGV0ZVNlc3Npb25WYWx1ZSI6ImU2NmE5NGQ1NzljZjc1ZmJhMzI3ZmY3MTZhZDY4YzUzYWFlMTE1MjgiLCJzZXNzaW9uSW5kZXgiOjJ9LHsia2V5IjoiY3VzdG9tZXJVbmlxdWVUb2tlbiIsInZhbHVlIjoiOTkwNDkxNzM3OTE5OSIsImVuYWJsZWQiOnRydWUsInR5cGUiOiJkZWZhdWx0Iiwic2Vzc2lvblZhbHVlIjoiOTkwNDkxNzM3OTE5OSIsImNvbXBsZXRlU2Vzc2lvblZhbHVlIjoiOTkwNDkxNzM3OTE5OSIsInNlc3Npb25JbmRleCI6M31d"><img src="https://run.pstmn.io/button.svg" alt="Run In Postman" width="128" height="32" /></Anchor>

https://www.postman.com/upayments-api/workspace/upayments-apis/environment/45792155-03059bb3-4e32-4b1f-93df-97453fcec331?action=share&source=copy-link&creator=45792155
