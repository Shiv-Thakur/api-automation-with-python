Feature: This feature is to verify authorization token

	@auth
	Scenario: Verify authorization token is successfully generated
		Given User hits "AccessOnBaseDocumentByDocID" api with id as "3144"
		Then verify status should be "200"