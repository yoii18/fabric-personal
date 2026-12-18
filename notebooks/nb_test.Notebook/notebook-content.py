# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "environment": {
# META       "environmentId": "9a64c20e-a319-8563-4313-f8de6ff42a52",
# META       "workspaceId": "00000000-0000-0000-0000-000000000000"
# META     }
# META   }
# META }

# CELL ********************

from common.module import APICreation, GetData, DataConversion
import pyspark

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

gdp_data_api_obj = APICreation()
data_conv = DataConversion()

gdp_data_get_obj = GetData(
    gdp_data_api_obj.url, gdp_data_api_obj.params, gdp_data_api_obj.headers
)

# [m for m in dir(data_conv) if not m.startswith("_")]

res = gdp_data_get_obj.get_response()
payload = gdp_data_get_obj.get_json_response(res)
keys = gdp_data_get_obj.get_payload_keys(payload)
pdf = data_conv.conv_to_df(payload=payload)

# print(payload["records"])
# print(keys)
# print(payload)
pdf.head()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
