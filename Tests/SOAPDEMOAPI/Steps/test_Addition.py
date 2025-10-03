from pytest_bdd import scenarios, then, given,when, parsers
import sys
import os
from Configuration.SOAPDEMOAPI.endpoints import Endpoints

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Tests.SOAPDEMOAPI.Steps import test_error
from Configuration.SOAPDEMOAPI.config import ConfigData
from Utility.SOAPDEMOAPI.SOAPRequestUtils import SOAPRequestUtils
from Utility.SOAPDEMOAPI.SOAPResponseUtils import SOAPResponseUtils

scenarios("../Features/Addition.feature")

@given(parsers.parse('user sends "{api_name}" api'))
def user_get_request_body_from_xml_file(api_request_context, api_respone_context, api_name):
    test_error.user_get_request_body_from_xml_file(api_request_context, api_respone_context, api_name)