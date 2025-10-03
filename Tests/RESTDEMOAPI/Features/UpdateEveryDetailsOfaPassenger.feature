Feature: This feature is to verify different scenarios for UpdateEveryDetailsOfaPassenger api

	@put1 @demo_api
	Scenario Outline: Verify user is able to update the every details of a passenger
		Given user hits "UpdateEveryDetailsOfaPassenger" api with id as "<id>"
		Then verify status should be "200"
		Then verify response message should be "Passenger data put successfully completed."
		Then verify passenger details are updated for the same "<id>"
		Examples:
			| id                       |
			| 6465fe90b149ab4098352f09 |