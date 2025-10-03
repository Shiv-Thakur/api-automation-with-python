import os
import sys
from requests import HTTPError, Timeout

sys.path.append(os.getcwd())

from Configuration.SOAPDEMOAPI.config import ConfigData


class CommonSOAPRequestUtils:
    
    def addorupdateheader(self, api_request_context, key, value):
        """
        This method updates the request header.
        Adds the key and value to dictionary if key is not present
        Else the old value will be updated with te new one
        """
        api_request_context.headers.update({key: value})

    def deleteheader(self, api_request_context, key):
        del api_request_context.headers[key]

    def post(self, api_request_context, api_response_context, endpoint, payload=None):
        """
        Sends a POST request. Returns Response object.
        It takes request_context, endpoint, data, header, etc. as arguments
        """
        URI = ConfigData.BASE_URL + endpoint
        try:
            response = api_request_context.post(
                url=URI, data=payload, verify=ConfigData.VERIFY_SSL_ERROR
            )
            api_response_context.set_response(response)
        except HTTPError as e:
            print("An HHTP error occured: " + str(e))
        except Timeout as e:
            print("Request Timeout Error occued: " + str(e))
        except Exception as e:
            print("An Error occured: " + str(e))
