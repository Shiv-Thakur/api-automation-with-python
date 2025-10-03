Feature: This feature is to verify scenarios for Subtraction of calculator api

    Background: Update header for the api
        Given user add or updates header for "Content-Type" as "text/xml; charset=utf-8"
        Given user add or updates header for "SOAPAction" as "http://tempuri.org/Subtract"

    @Substract @soap
    Scenario: Subtract two numbers
        Given user sends "Subtract" api with "11" and "10"
        Then verify status should be "200"
        Then verify result for "Subtract" is "1"