Feature: This feature is to verify scenarios based on addition api

  Background: Update header for the api
    Given user add or updates header for "Content-Type" as "text/xml; charset=utf-8"
    Given user add or updates header for "SOAPAction" as "http://tempuri.org"


  @test1 @soap
  Scenario: Verify updated header,status code and result obtained after sending soap api for addition in calculator
    Given user removes header for "SOAPAction" key
    And user add or updates header for "SOAPAction" as "http://tempuri.org/Add"
    And user sends "Addition" api
    Then verify status should be "200"
    Then verify result for "Add" is "10"