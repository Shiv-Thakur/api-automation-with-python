from pytest_bdd import scenarios, then, given, parsers
import sys
import os

from Utility.miscUtils import miscUtils

sys.path.append(os.getcwd())
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils
from Configuration.RESTDEMOAPI.endpoints import Endpoints

scenarios("../Features/UpdateEveryDetailsOfaPassenger.feature")



@given(parsers.parse('user hits "{api_name}" api with id as "{passenger_id}"'))
def user_hits_api_with_endpoint_and_id(
    api_request_context, api_respone_context, api_name, passenger_id
):
    endpoint = Endpoints.__dict__[api_name] + passenger_id
    request_body = miscUtils.json_to_dict("TestData/RESTDEMOAPI/PassengerDeails.json")
    print(endpoint, request_body, sep="\n")
    RESTRequestUtils().put(
        api_request_context,
        api_respone_context,
        endpoint,
        json_data=request_body,
    )


@then(
    parsers.parse('verify passenger details are updated for the same "{passenger_id}"')
)
def Verify_passenger_details_updated_for_given_id(
    api_request_context, api_respone_context, passenger_id
):
    endpoint = Endpoints.__dict__['GetPassengerDetailsByPassengerID'] + passenger_id
    request_body = miscUtils.json_to_dict("TestData/RESTDEMOAPI/PassengerDeails.json")
    print(endpoint, request_body, sep="\n")
    RESTRequestUtils().get(
        api_request_context,
        api_respone_context,
        endpoint,
    )
    response_body = api_respone_context.get_response_json()
    print(response_body)
    for key in request_body.keys():
        if response_body[key] != request_body[key] and key != "airline":
            assert False
        elif key == "airline" and response_body[key][0]["id"] != request_body[key]:
            assert False
        else:
            assert True
