import inspect
import json
import os
import re
import sys

import PyPDF2
import xmltodict

sys.path.append(os.getcwd())


class miscUtils:

    """
        This method takes a dictionary as argument, returns all of its Keys. 
    """

    @staticmethod
    def getAllKeysFromDict(dicttobefound):
        return dicttobefound.keys()

    """
        This method takes a dictionary as argument, returns all of its Values. 
    """

    @staticmethod
    def getAllValuesFromDict(dicttobefound):
        return dicttobefound.values()

    """
        This method takes a dictionary and key as argument, returns value for the key provided. 
        Returns NONE if the key is not found in dictionary
    """

    @staticmethod
    def getValueForASpecificKeyFromDict(dicttobefound, key):
        return dicttobefound.get(key)

    """
        This method takes path of a file as argument, returns contents of the file in string format. 
    """

    @staticmethod
    def readFileContentAsString(filepath):
        try:
            file = open(filepath, "r")
            filecontent = file.read()
            file.close()
            return filecontent
        except:
            print("File not found in provided path!!")

    @staticmethod
    def xml_to_dict(xml_string):
        """
        This method takes a string xml or xml file path and returns the corresponding python dictionary
        """
        if xml_string.endswith(".xml"):
            file = open(xml_string, "r")
            xml_string = file.read()
            file.close()
        python_dict = xmltodict.parse(str(xml_string))
        return python_dict

    @staticmethod
    def json_to_dict(json_string):
        """
        This method takes a string json or json file path and returns the corresponding python dictionary
        """
        if json_string.endswith(".json"):
            file = open(json_string, "r")
            json_string = file.read()
            file.close()
        python_dict = json.loads(str(json_string))
        return python_dict

    @staticmethod
    def getspecificattributevalueofclass(classname, attributename):
        attrval = None
        for i in inspect.getmembers(classname):
            if str(i[0]) == attributename:
                attrval = str(i[1])
                break

        if attrval is not None:
            return attrval

        else:
            print("provided attribute is not available!!")


    @staticmethod
    def read_specific_word_from_pdf_file(filepath,key):
        pdfFileObj = open(filepath, 'rb')
        pdf_Reader = PyPDF2.PdfReader(pdfFileObj)

        pageObj = pdf_Reader.pages[0]
        page_text = pageObj.extract_text()
        split_list = re.split(': |, |\*|\n', page_text)

        new_list = []
        for i in split_list:
            new = i.replace(' ', '')
            new_list.append(new)

        new_list = list(dict.fromkeys(new_list))

        file_content_as_a_dictionary = {new_list[i]: new_list[i + 1] for i in range(0, len(new_list), 2)}

        URI = file_content_as_a_dictionary.get(key)
        return URI


    @staticmethod
    def read_specific_word_from_text_file(filepath,key):
        with open(filepath) as f:
            pageObj = f.readlines()

        new_list = []
        for i in range(len(pageObj)):
            new_list.append(pageObj[i].strip('\n'))

        d = dict()
        for word in new_list:
            l2 = word.split(':')
            d[l2[0]] = l2[1]

        URI = d.get(key)
        return URI
