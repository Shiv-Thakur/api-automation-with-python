Feature: This feature is to verify different scenarios for UpdatePassengerNameForPassengerID api

    @patch1 @demo_api
    Scenario Outline: Verify user is able to update the passenger name of a existing passenger
        Given user updates the passenger "<field_name>" with "<passenger_name>" for "<id>"
        Then verify status should be "200"
        Then verify response message should be "Passenger data updated successfully."
        Then verify "<passenger_name>" is updated for the passenger with "<id>"
        Examples:
            | id                       | passenger_name | field_name |
            | 6465fe90b149ab4098352f09 | John Sane      | name       |