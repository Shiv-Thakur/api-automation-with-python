from pytest_bdd import scenarios, then, given, parsers
import sys
import os


sys.path.append(os.getcwd())
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils
from Utility.RESTDEMOAPI.RESTResponseUtils import RESTResponseUtils
from Utility.miscUtils import miscUtils
from Configuration.RESTDEMOAPI.endpoints import Endpoints


scenarios("../Features/ReadAirlineByAirlineID.feature")


@given(parsers.parse('User hits GetAirlineByAirlineID api with endpoint as "{endpoint}" and id as "{airlineid}"'))
def user_hits_getairlineByAirlineID_api_with_endpoint_and_id(api_request_context, api_respone_context, endpoint, airlineid):
    RESTRequestUtils().get(api_request_context, api_respone_context, endpoint+airlineid)


@then(parsers.parse('verify response schema is valid'))
def verify_response_schema_is_valid(api_respone_context):
    assert RESTResponseUtils().json_schema_validator("TestData/RESTDEMOAPI/SampleJSONSchema.json", api_respone_context.get_response())


@then(parsers.parse('verify response is having "{key}" value as "{expectedvalue}"'))
def verify_response_is_having_key_value(api_respone_context, key, expectedvalue):
    actualvalue = miscUtils.getValueForASpecificKeyFromDict(api_respone_context.get_response_json(), key)
    assert str(actualvalue) == expectedvalue


@given(parsers.parse('User hits "{apiname}" api with id as "{airlineid}"'))
def user_hits_api_with_endpoint_and_id(api_request_context, api_respone_context, apiname, airlineid): 
    RESTRequestUtils().get(api_request_context, api_respone_context, miscUtils.getspecificattributevalueofclass(Endpoints(), apiname) + airlineid)


@then(parsers.parse('User verify that response title has "{text}" in it'))
def user_verify_response_with_error_text(api_respone_context,text):
    response = api_respone_context.get_response_content()
    actual_text = RESTResponseUtils().extarct_specific_tag_value(response,"title")
    assert text in actual_text


@then(parsers.parse('User verify that response status text has "{text}" in it'))
def verify_status_text(api_respone_context,text):
    response =api_respone_context.get_status_text()
    assert str(response) == str(text)


@then(parsers.parse('verify the response length is "{length}"'))
def user_verifies_the_length_of_response(api_respone_context,length):
    response = api_respone_context.get_response_json()
    assert int(len(response)) == int(length)
