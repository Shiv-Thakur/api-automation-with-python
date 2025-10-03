from pytest_bdd import scenarios, then, given, parsers
import sys
import os
from Configuration.RESTDEMOAPI.endpoints import Endpoints

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils

scenarios("../Features/UpdatePassengerNameForPassengerID.feature")



@given(
    parsers.parse(
        'user updates the passenger "{field_name}" with "{field_value}" for "{passenger_id}"'
    )
)
def user_sends_UpdatePassengerDetails_api(
    api_request_context, api_respone_context, field_name, field_value, passenger_id
):
    endpoint = (
        miscUtils.getspecificattributevalueofclass(
            Endpoints, "GetPassengerDetailsByPassengerID"
        )
        + passenger_id
    )
    request_body = {f"{field_name}": f"{field_value}"}
    RESTRequestUtils().patch(
        api_request_context,
        api_respone_context,
        endpoint,
        json_data=request_body,
    )


@then(
    parsers.parse(
        'verify "{expected_passenger_name}" is updated for the passenger with "{passenger_id}"'
    )
)
def Verify_passenger_detail_is_updated(
    api_request_context, api_respone_context, expected_passenger_name, passenger_id
):
    endpoint = (
        miscUtils.getspecificattributevalueofclass(
            Endpoints, "GetPassengerDetailsByPassengerID"
        )
        + passenger_id
    )
    RESTRequestUtils().get(
        api_request_context,
        api_respone_context,
        endpoint,
    )
    actual_passenger_name = api_respone_context.get_response_json()["name"]
    print(actual_passenger_name)
    assert actual_passenger_name == expected_passenger_name
