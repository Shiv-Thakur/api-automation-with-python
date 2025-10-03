from pytest_bdd import scenarios, then, given, parsers
import sys
import os

sys.path.append(os.getcwd())

from Configuration.SOAPDEMOAPI.endpoints import Endpoints
from Utility.SOAPDEMOAPI.SOAPRequestUtils import SOAPRequestUtils


scenarios("../Features/Subtraction.feature")


@given(parsers.parse('user sends "{api_name}" api with "{number_1}" and "{number_2}"'))
def user_sends_calculator_api_with_numbers(
    api_request_context, api_respone_context, api_name, number_1, number_2
):
    endpoint = Endpoints.CreateCalculatorDetails
    request_body = SOAPRequestUtils().create_request_body(api_name, number_1, number_2)
    SOAPRequestUtils().post(
        api_request_context, api_respone_context, endpoint, payload=request_body
    )