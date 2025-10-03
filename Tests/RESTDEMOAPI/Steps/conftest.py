import os
import sys

import pytest
import requests
from pytest_bdd import given, parsers, scenarios, then

from Configuration.RESTDEMOAPI.config import ConfigData
from Utility.miscUtils import miscUtils
from Utility.RESTDEMOAPI.RESTRequestUtils import RESTRequestUtils
from Utility.RESTDEMOAPI.RESTResponseUtils import Response, RESTResponseUtils

sys.path.append(os.getcwd())


@pytest.fixture()
def api_request_context():
    request_context = requests.Session()
    # Setting global header which will be accessed across features
    request_context.headers = RESTRequestUtils().header_dict.copy()
    yield request_context
    request_context.close()


@pytest.fixture(scope="session")
def get_idp_token():
    token_context = requests.post(
        url=ConfigData.BASE_URL_AUTH,
        headers={"Content-Type": ConfigData.CONTENT_TYPE_AUTH},
        data={"grant_type": ConfigData.GRANTTYPE,
              "client_id": ConfigData.CLIENT_ID,
              "username": ConfigData.USER_IDP,
              "password": ConfigData.PASSWORD_IDP},
        verify=False
    )
    yield token_context
    token_context.close()


@pytest.fixture()
def api_request_context_auth(get_idp_token):
    request_context_auth = requests.Session()
    request_context_auth.headers = RESTRequestUtils().header_dict_auth.copy()
    token_value = miscUtils.getValueForASpecificKeyFromDict(RESTResponseUtils().parseJSONbodyToDictionary(get_idp_token), "access_token")
    token_type = miscUtils.getValueForASpecificKeyFromDict(RESTResponseUtils().parseJSONbodyToDictionary(get_idp_token), "token_type")
    RESTRequestUtils().addorupdateheader(request_context_auth, "Authorization", token_type+" "+token_value)
    yield request_context_auth
    request_context_auth.close()


@pytest.fixture()
def api_respone_context():
    response_context = Response("None")
    yield response_context


@then(parsers.parse('verify status should be "{status_code}"'))
def verify_status_code(api_respone_context, status_code):
    assert api_respone_context.get_status_code() == int(status_code)


@then(parsers.parse('verify response message should be "{expected_message}"'))
def verify_response_message(api_respone_context, expected_message):
    response = api_respone_context.get_response()
    print(response.text)
    actual_message = RESTResponseUtils().get_response_message(response)
    assert actual_message == expected_message


@given(
    parsers.parse(
        'user hits "{file}" api after reading details from "{file_extension}" file'
    )
)
def user_hits_GetAirlineByAirlineID_for_different_file_types(
    file_extension, file, api_request_context, api_respone_context
):
    file_name = f"{file}" + f".{file_extension}"
    file_path = ConfigData.TEST_DATA_DIRECTORY + "\\" + f"{file_name}"
    if file_extension == "pdf":
        uri = miscUtils.read_specific_word_from_pdf_file(file_path, "uri")
        id = miscUtils.read_specific_word_from_pdf_file(file_path, "id")
    elif file_extension == "txt":
        uri = miscUtils.read_specific_word_from_text_file(file_path, "uri")
        id = miscUtils.read_specific_word_from_text_file(file_path, "id")
    endpoint = f"{uri}" + f"/{id}"
    RESTRequestUtils().get(api_request_context, api_respone_context, endpoint)


@given(parsers.parse('user add or updates header for "{key}" as "{value}"'))
def user_adds_a_new_header(api_request_context, key, value):
    RESTRequestUtils().addorupdateheader(api_request_context, key, value)


@given(parsers.parse('user removes header for "{key}" key'))
def user_removes_a_header(api_request_context, key):
    RESTRequestUtils().deleteheader(api_request_context, key)


#  Headers are resetted to global header for each scenario
#  This don't need to be called explicitly until it is required to reset headers within the same scenario
@given(parsers.parse("user reset the header"))
def reset_the_header(api_request_context):
    api_request_context.headers = RESTRequestUtils().header_dict.copy()
