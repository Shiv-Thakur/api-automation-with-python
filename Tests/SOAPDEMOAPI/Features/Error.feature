Feature: This feature is to verify error scenarios


  @test2 @soap @error
  Scenario: Verify soap fault error when header is not defined for the specific api
    Given user sends "subtract" api without header
    Then verify status should be "415"
    Then User verify that response status text contain "Unsupported Media Type"


  @test3 @soap @error
    Scenario: Verify soap fault error when xml file has not the correct format and header is not passed
      Given user sends "divide_error" api without header
      Then verify status should be "500"
      Then User verify that response status text contain "Internal Server Error"


  @test4 @soap @error
    Scenario: Verify soap fault error when xml file has not the correct format
      Given user add or updates header for "Content-Type" as "text/xml; charset=utf-8"
      Given user add or updates header for "SOAPAction" as "http://tempuri.org"
      Given user removes header for "SOAPAction" key
      And user add or updates header for "SOAPAction" as "http://tempuri.org/Divide"
      Given user sends "divide_error" api
      Then verify status should be "400"
      Then User verify that response status text contain "Bad Request"


      @test7 @soap @error
      Scenario Outline: verify soap error when user doesnot pass the header
        Given user sends "<api_name>" api without header
        Then verify status should be "<status_code>"
        Then User verify that response status text contain "<message>"
        Examples:
          | api_name | status_code | message |
          | subtract | 415 | Unsupported Media Type |
          | divide_error | 500 | Internal Server Error |