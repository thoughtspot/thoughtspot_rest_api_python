import os
import requests.exceptions
import json

from thoughtspot_rest_api_v1 import *


# Example functions for reporting of various counts of objects
# Useful for reporting various users / groups / domains / orgs for contractual compliance

#
server = os.getenv('server')        # or type in yourself

# Supply access token from REST API Playground or provide username/password securely
full_access_token = ""

username = os.getenv('username')  # or type in yourself
password = os.getenv('password')  # or type in yourself

org_id = 0  # if using full_access_token, org_id will be determined by your Org in ThoughtSpot playground

ts: TSRestApiV2 = TSRestApiV2(server_url=server)
if full_access_token != "":
    ts.bearer_token = full_access_token
else:
    try:
        auth_token_response = ts.auth_token_full(username=username, password=password,
                                                 validity_time_in_sec=3000, org_id=org_id)
        ts.bearer_token = auth_token_response['token']
    except requests.exceptions.HTTPError as e:
        print(e)
        print(e.response.content)
        exit()


try:

    # This example is hitting a Liveboard with data from the "TS: AI and BI Stats (Beta)" Model


    liveboard_id = "7ed37337-44cd-47c9-b6f1-2847a4227356"
    viz_ids = ["48465e4e-2a18-4ef5-a965-b0ecbbc25ac1"]

    # Runtime filters can be changed programmatically
    # They do not override filters in the Viz or Liveboard, so if you want to use them
    # make sure you don't have a saved filter in place that will result in 0 records with both happening
    # Note the syntax - each filter has three values that are linked by the number at the end
    runtime_filters = {
        # To filter to a particular user
        "col1" : "user",
        "op1" : "EQ",
        "val1" : "bryant.howell@thoughtspot.com",

        # To filter to specific Liveboards, put their GUIDs in the array
        "col2" : "Object ID",
        "op2" : "IN",
        "val2" : ["9f4c2f30-abb5-4346-bcf0-f2afbabcd726", "5f4da531-2284-4208-bca9-7d0de32b3844"]
    }

    # runtime_filters = {}    # uncomment to remove the filters

    req = {
            "metadata_identifier": liveboard_id,
            "data_format": "COMPACT",
            "record_offset": 0,
            "record_size": 10,  # use -1 to get ALL data
            "visualization_identifiers": viz_ids
        }

    # Don't add runtime filters to request if the variable is an empty object
    if len(runtime_filters) > 0:
        req["runtime_filter"] = runtime_filters

    data = ts.metadata_liveboard_data(request=req)
    print(json.dumps(data, indent=2))

    # Do whatever else you'd like with the data

except requests.exceptions.HTTPError as e:
    print(e)
    print(e.response.content)
    exit()