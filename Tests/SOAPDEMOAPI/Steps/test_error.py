from pytest_bdd import scenarios, then, given,when, parsers
import sys
import os

from Configuration.SOAPDEMOAPI.config import ConfigData
from Configuration.SOAPDEMOAPI.endpoints import Endpoints

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Utility.SOAPDEMOAPI.SOAPRequestUtils import SOAPRequestUtils
scenarios("../Features/Error.feature")


@given(parsers.parse('user sends "{api_name}" api'))
def user_get_request_body_from_xml_file( api_request_context, api_respone_context, api_name):
    file_name = f"{api_name}" + ".xml"
    file_path = ConfigData.TEST_DATA_DIRECTORY + "\\" + f"{file_name}"
    endpoint = Endpoints.CreateCalculatorDetails
    payload = miscUtils.readFileContentAsString(file_path)
    SOAPRequestUtils().post(api_request_context,api_respone_context,endpoint, payload=payload)


@then(parsers.parse('User verify that response status text contain "{message}"'))
def verify_status_text(api_respone_context,message):
    response =api_respone_context.get_status_text()
    assert str(response) == str(message)

@given(parsers.parse('user sends "{api_name}" api without header'))
def user_get_request_body_from_xml_file_without_header( api_request_context, api_respone_context, api_name):
    file_name = f"{api_name}" + ".xml"
    file_path = ConfigData.TEST_DATA_DIRECTORY + "\\" + f"{file_name}"
    endpoint = Endpoints.CreateCalculatorDetails
    payload = miscUtils.readFileContentAsString(file_path)
    SOAPRequestUtils().post(api_request_context,api_respone_context,endpoint, payload=payload)