class ConfigData:

    BASE_URL = "https://api.instantwebtools.net/"
    # BASE_URL = "https://rdv-008248.hylandqa.net/"

    CONTENT_TYPE = "application/json; charset=UTF-8" #Use "application/json" or "application/xml" as required

    VERIFY_SSL_ERROR = False

    TEST_DATA_DIRECTORY = "TestData\\RESTDEMOAPI"

    ############################################################
    #                  IDP Details                             #
    ############################################################

    BASE_URL_AUTH = "https://rdv-008248.hylandqa.net/identityprovider/connect/token?dp-tenant=OnBase"

    CONTENT_TYPE_AUTH = "application/x-www-form-urlencoded"

    GRANTTYPE = "password"

    CLIENT_ID = "dbfb119a-4e6e-4ebf-b714-a6ae176fd50d"

    USER_IDP = "manager"

    PASSWORD_IDP = "password1"
