import os
import sys

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Utility.GenericResponseUtils import GenericResponse, GenericResponseUtils

class Response(GenericResponse):
    def __init__(self, response):
        self.api_response = response


class SOAPResponseUtils(GenericResponseUtils):
    

    def get_calculation_result(self, calculation, response_body_text):
        """
        This method takes type of calculation and reponse text as parameter and returns the return of calculation
        """
        response_dict = miscUtils.xml_to_dict(response_body_text)
        result = response_dict["soap:Envelope"]["soap:Body"][f'{calculation}Response'][f'{calculation}Result']
        return result
