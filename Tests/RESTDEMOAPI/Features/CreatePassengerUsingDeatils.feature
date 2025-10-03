Feature: This feature is to verify different scenarios for CreatePassengerUsingDeatils api

	Background: Update header for the api
		Given user add or updates header for "test_header1" as "test_header_value1"
		Given user add or updates header for "test_header2" as "test_header_value2"


	@CreatePassengerUsingDeatils @post1 @demo_api
	Scenario: Verify user is able to create passenger with the details
		Given user sends "CreatePassengerUsingDeatils" api along with passenger details
		Then verify status should be "200"
		Then verify passenger is created with correct details

	@CreatePassengerUsingDeatils @post2 @demo_api
	Scenario Outline: Verify user is able to create passenger with the details sent from feature file
		Given user adds a passenger with "<field_name>" as "<passenger_name>", "<field_trips>" as "<trips>", "<field_airline>" as "<airline_id>"
		Then verify status should be "200"
		Then verify passenger added with "<field_name>" as "<passenger_name>", "<field_trips>" as "<trips>", "<field_airline>" as "<airline_id>"
		Examples:
			| field_name | passenger_name | field_trips | trips | field_airline | airline_id |
			| name       | John Sane      | trips       | 251   | airline       | 13         |
