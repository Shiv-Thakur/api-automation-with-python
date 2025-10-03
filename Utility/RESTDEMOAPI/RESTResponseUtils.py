import os
import sys


sys.path.append(os.getcwd())

from Utility.GenericResponseUtils import GenericResponse, GenericResponseUtils


class Response(GenericResponse):
    def __init__(self, response):
        self.api_response = response


class RESTResponseUtils(GenericResponseUtils):
    
    def get_response_message(self, response):
        """
        This method takes api response as argument and returns message returned in response (success/failure mesage)
        """
        response_dict = RESTResponseUtils().parseJSONbodyToDictionary(response)
        return response_dict["message"]
