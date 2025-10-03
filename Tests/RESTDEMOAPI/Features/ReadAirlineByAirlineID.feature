Feature: This feature is to verify different scenarios for GetAirlineByAirlineID api

	@get1 @getapi @demo_api
	Scenario: Verify Response schema and status code when Endpoint and ID is sent from feature file
		Given User hits GetAirlineByAirlineID api with endpoint as "v1/airlines/" and id as "5"
		Then verify status should be "200"
		Then verify response schema is valid
		Then verify response is having "id" value as "5"
		Then verify the response length is "8"

	@get2 @getapi @demo_api
	Scenario: Verify status code, Value of Name attribute when Endpoint is read from config type file and ID is sent from feature file
		Given User hits "GetAirlineByAirlineID" api with id as "5"
		Then verify status should be "200"
		Then verify response is having "name" value as "Sri Lankan Airways 667"

	@get3 @getapi @demo_api
	Scenario Outline: Verify different status codes when valid/invalid id and/or endpoint is passed
		Given User hits GetAirlineByAirlineID api with endpoint as "<endpoint>" and id as "<airlineID>"
		Then verify status should be "<statuscode>"
		Examples:
			| endpoint     | airlineID | statuscode |
			| v1/airlines/ | 5         | 200        |
			| v1/airline/  | 5         | 404        |
			| v1/airlines/ | -10       | 204        |


	@get4 @getapi @demo_api
	Scenario: Verify response error message when invalid endpoint is passed
		Given User hits GetAirlineByAirlineID api with endpoint as "v/airlines/" and id as "1"
		Then verify status should be "404"
		Then User verify that response title has "Error" in it

	@get5 @getapi @demo_api
	Scenario: Verify response status text when invalid id is passed
		Given User hits GetAirlineByAirlineID api with endpoint as "v1/airlines/" and id as "156"
		Then verify status should be "204"
		Then User verify that response status text has "No Content" in it


	@get6 @getapi @demo_api
	Scenario: verify the response status code if user add or remove a header
		Given user add or updates header for "test_header" as "test_header_value"
		Given User hits GetAirlineByAirlineID api with endpoint as "v1/airlines/" and id as "5"
		Then verify status should be "200"
		Given user removes header for "test_header" key
		Given User hits GetAirlineByAirlineID api with endpoint as "v1/airlines/" and id as "5"
		Then verify status should be "200"


	@get7 @getapi @demo_api
	Scenario Outline: user hits api with the information present in different file types
		Given user hits "<api_name>" api after reading details from "<file_extension>" file
		Then verify status should be "<status>"
		Examples:
			| api_name              | file_extension | status |
			| GetAirlineByAirlineID | pdf            | 200    |
			| GetAirlineByAirlineID | txt            | 200    |


	@get9 @getapi @demo_api
	Scenario: user resets the header to orginal one
		Given user add or updates header for "test_header" as "test_header_value"
		Given User hits GetAirlineByAirlineID api with endpoint as "v1/airlines/" and id as "5"
		Then verify status should be "200"
		Given user reset the header
