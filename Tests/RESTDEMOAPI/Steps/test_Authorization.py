from pytest_bdd import scenarios, then, given, parsers
import sys
import os
from Tests.RESTDEMOAPI.Steps import test_ReadAirlineByAirlineID

sys.path.append(os.getcwd())

scenarios("../Features/Authorization.feature")


@given(parsers.parse('User hits "{apiname}" api with id as "{docid}"'))
def user_hits_api_with_endpoint_and_id(api_request_context_auth, api_respone_context, apiname, docid):
    test_ReadAirlineByAirlineID.user_hits_api_with_endpoint_and_id(api_request_context_auth, api_respone_context, apiname, docid)



