import os
import sys
import xmltodict

sys.path.append(os.getcwd())

from Utility.miscUtils import miscUtils
from Configuration.SOAPDEMOAPI.config import ConfigData
from Utility.CommonSOAPRequestUtils import CommonSOAPRequestUtils

class SOAPRequestUtils(CommonSOAPRequestUtils):
    # Dictionary of header key and their values stored in configuration file
    header_dict = {"Content-Type": ConfigData.CONTENT_TYPE, "Connection": "keep-alive"}
    # header_dict_auth = {"Content-Type": ConfigData.CONTENT_TYPE_AUTH, "Connection": "keep-alive"}

    def create_request_body(self, api_name, num_A, num_B):
        """
        This method takes the attribute values and returns request body xml
        """
        try:
            template_dict = miscUtils.xml_to_dict(
                "TestData/SOAPDEMOAPI/calculatorBodyTemplate.xml"
            )
            body_dict = template_dict["soap:Envelope"]["soap:Body"]
            body_dict[api_name] = body_dict.pop("Calculate")
            body_dict[api_name]["intA"] = num_A
            body_dict[api_name]["intB"] = num_B
            template_dict["soap:Envelope"]["soap:Body"] = body_dict
            request_body = xmltodict.unparse(template_dict)
            return request_body
        except Exception as e:
            print("Data provided is in wrong format : " + str(e))
