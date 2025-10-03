from pytest_bdd import scenarios, then, given, parsers
import sys
import os
from Configuration.RESTDEMOAPI.endpoints import Endpoints

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils

scenarios("../Features/CreatePassengerUsingDeatils.feature")


@given(parsers.parse('user sends "{api_name}" api along with passenger details'))
def user_sends_CreatePassengerUsingDeatils_api(
    api_request_context, api_respone_context, api_name
):
    endpoint = miscUtils.getspecificattributevalueofclass(Endpoints, api_name)
    request_body = miscUtils.json_to_dict("TestData/RESTDEMOAPI/PassengerDeails.json")
    RESTRequestUtils().post(
        api_request_context,
        api_respone_context,
        endpoint,
        json_data=request_body,
    )


@then(parsers.parse("verify passenger is created with correct details"))
def Verify_passenger_is_created_with_details(api_request_context, api_respone_context):
    passenger_id = api_respone_context.get_response_json()["_id"]
    endpoint = (
        miscUtils.getspecificattributevalueofclass(
            Endpoints, "GetPassengerDetailsByPassengerID"
        )
        + passenger_id
    )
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


@given(
    parsers.parse(
        'user adds a passenger with "{field_name}" as "{passenger_name}", "{field_trips}" as "{trips}", "{field_airline}" as "{airline_id}"'
    )
)
def user_sends_CreatePassengerUsingDeatils_api_with_dynamic_request_body(
    api_request_context,
    api_respone_context,
    field_name,
    passenger_name,
    field_trips,
    trips,
    field_airline,
    airline_id,
):  
    attribute_keys = [field_name, field_trips, field_airline]
    attribute_values = [passenger_name, int(trips), int(airline_id)]
    endpoint = miscUtils.getspecificattributevalueofclass(
        Endpoints, "CreatePassengerUsingDeatils"
    )
    request_body = RESTRequestUtils().create_request_body(
        attribute_keys, attribute_values
    )
    RESTRequestUtils().post(
        api_request_context,
        api_respone_context,
        endpoint,
        json_data=request_body,
    )
    print(request_body)


@then(
    parsers.parse(
        'verify passenger added with "{field_name}" as "{passenger_name}", "{field_trips}" as "{trips}", "{field_airline}" as "{airline_id}"'
    )
)
def Verify_passenger_is_created_with_provided_dynamic_details(
    api_request_context,
    api_respone_context,
    field_name,
    passenger_name,
    field_trips,
    trips,
    field_airline,
    airline_id,
):
    attribute_keys = [field_name, field_trips, field_airline]
    attribute_values = [passenger_name, int(trips), int(airline_id)]
    passenger_id = api_respone_context.get_response_json()["_id"]
    endpoint = (
        miscUtils.getspecificattributevalueofclass(
            Endpoints, "GetPassengerDetailsByPassengerID"
        )
        + passenger_id
    )
    request_body = RESTRequestUtils().create_request_body(
        attribute_keys, attribute_values
    )
    RESTRequestUtils().get(
        api_request_context,
        api_respone_context,
        endpoint,
    )
    response_body = api_respone_context.get_response_json()
    print(request_body, response_body)
    for key in request_body.keys():
        if key != "airline" and response_body[key] != request_body[key]:
            assert False
        elif key == "airline" and response_body[key][0]["id"] != request_body[key]:
            assert False
        else:
            assert True
