from pytest_bdd import scenarios, then, given, parsers
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils


scenarios("../Features/DeletePassengerUsingPassengerID.feature")


@given(parsers.parse('User hits DeletePassengerByPassengerID api with endpoint as "{endpoint}" and id as "{passengerid}"'))
def user_hits_DeletePassengerByPassengerID_api_with_endpoint_and_id(api_request_context, api_respone_context, endpoint, passengerid):
    RESTRequestUtils().delete(api_request_context, api_respone_context, endpoint+passengerid)
