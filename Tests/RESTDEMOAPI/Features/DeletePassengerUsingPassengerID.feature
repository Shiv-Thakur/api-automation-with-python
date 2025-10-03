Feature: This feature is to verify different scenarios for GetAirlineByAirlineID api

  @delete1 @demo_api
  Scenario: Verify success message and status code when a passenger is removed using ID
    Given User hits DeletePassengerByPassengerID api with endpoint as "v1/passenger/" and id as "647dc5271c6acf30ca734280"
    Then verify status should be "200"
    Then verify response message should be "Passenger data deleted successfully."