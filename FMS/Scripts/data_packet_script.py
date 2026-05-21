import requests
import seleniumProject.shared_resources as shared_resources
import threading
import datetime
import json
import random
from random import randint
import time
import _thread
from time import sleep
import sys

global SIMULATED_DATA_STOP_POINT, SIMULATED_DATA_START_POINT, spd, lat, lon, fuelVol


ENV = "STAG"

# SIMULATED_DEVICE_START_ID = 999666333222001
SIMULATED_DEVICE_COUNT = 1
DATA_TRANSMISSION_FREQUENCY = 3

fuelVol = 100.00

PROD_PROVISIONER_SERVER = "iot.hypernymbiz.com"
PROD_PROVISIONER_PORT = "9003"

STAG_PROVISIONER_SERVER = "staging-iot.hypernymbiz.com"
STAG_PROVISIONER_PORT = "9002"

DEV_PROVISIONER_SERVER = "20.101.77.49"
DEV_PROVISIONER_PORT = "9001"

if ENV == "PROD":
    PROVISIONER_SERVER = PROD_PROVISIONER_SERVER
    PROVISIONER_PORT = PROD_PROVISIONER_PORT
elif ENV == "STAG":
    PROVISIONER_SERVER = STAG_PROVISIONER_SERVER
    PROVISIONER_PORT = STAG_PROVISIONER_PORT
elif ENV == "DEV":
    PROVISIONER_SERVER = DEV_PROVISIONER_SERVER
    PROVISIONER_PORT = DEV_PROVISIONER_PORT

print("Prov Env:", ENV)
print("Prov Server Adress:", PROVISIONER_SERVER, ":", PROVISIONER_PORT)

vehicleData = {
    "map_trail": [
        # ORIGIN
        # Islamabad International Airport, New IslIamabad Airport Rd, Islamabad, Rawalpindi,
        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:00:00", "spd": 26.0, "lat": 33.55669588754336, "lon": 72.83408085967757,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:10:10", "spd": 43.0, "lat": 33.559191412382255, "lon": 72.83897119516352,
         "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:20:43", "spd": 60.0, "lat": 33.55803850966458, "lon": 72.84530632679719,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:30:39", "spd": 80.0, "lat": 33.55667316114359, "lon": 72.85393121209003,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:40:41", "spd": 70.0, "lat": 33.55566845693901, "lon": 72.86329802299946,
         "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 07:50:33", "spd": 65.0, "lat": 33.55456493587135, "lon": 72.86625155747333,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:01:19", "spd": 65.0, "lat": 33.54945054355874, "lon": 72.86620864213253,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:11:21", "spd": 65.0, "lat": 33.539590676968245, "lon": 72.88349976417967,
         "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:22:44", "spd": 60.0, "lat": 33.5357078729117, "lon": 72.8958442712848,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:32:22", "spd": 60.0, "lat": 33.518718553699024, "lon": 72.88501371211869,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:42:48", "spd": 43.0, "lat": 33.461610002975995, "lon": 72.83610151338023,
         "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 08:52:33", "spd": 40.0, "lat": 33.40835249527451, "lon": 72.82678490260095,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:00:49", "spd": 40.0, "lat": 33.351073962870444, "lon": 72.81222769779188,
         "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # STOP: 1
        # Chakri Service Area M-Tag center, 8Q9P+Q3X, Kolian Hamid, Kholian Hamid, Rawalpindi,
        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:10:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
         "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:11:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
         "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:12:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:13:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:14:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:15:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:16:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:17:41", "spd": 0.0, "lat": 33.319486931228774, "lon": 72.7852282818791,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # #------------------------------------------

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:20:43", "spd": 20.0, "lat": 33.28869573135188, "lon": 72.7748448014868,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:32:29", "spd": 36.0, "lat": 33.244488208131635, "lon": 72.73152256684807,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:40:31", "spd": 43.0, "lat": 33.18992829291725, "lon": 72.66211382267994,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 09:50:45", "spd": 50.0, "lat": 33.12772752181429, "lon": 72.62787528206084,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:01:19", "spd": 55.0, "lat": 33.04498489077514, "lon": 72.63835646692817,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:11:41", "spd": 60.0, "lat": 32.944524218759256, "lon": 72.68175769254744,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:20:53", "spd": 60.0, "lat": 32.85681611760963, "lon": 72.6520609990781,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:32:47", "spd": 75.0, "lat": 32.79261788744115, "lon": 72.68676537078875,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # # STOP: 2
        # # Kallar Kahar Motorway Service Area - South Bound, QPJ8+8M9, Lahore-Islamabad Mtwy,
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:40:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:41:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:42:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:43:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:44:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:45:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:46:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:47:11", "spd": 0.0, "lat": 32.78079099892657, "lon": 72.71674029355934,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # # ------------------------------------------

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 10:50:53", "spd": 20.0, "lat": 32.745222386003704, "lon": 72.7433637757706,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:02:09", "spd": 50.0, "lat": 32.681629737242226, "lon": 72.75861972443502,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:10:10", "spd": 80.0, "lat": 32.64309936939707, "lon": 72.76153116392182,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:20:43", "spd": 90.0, "lat": 32.561572094213034, "lon": 72.80951170591963,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:25:39", "spd": 101.0, "lat": 32.47182848019179, "lon": 72.86536857881784,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # # STOP: 3
        # # Bhera Motorway Service Area - South Bound, Lahore-Islamabad Mtwy, Sargodha, Punjab, Pakistan
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:32:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:33:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:34:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:35:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:36:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:37:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:38:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:39:41", "spd": 0.0, "lat": 32.4552660068441, "lon": 72.88810026880263,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        # # ------------------------------------------

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:40:23", "spd": 20.0, "lat": 32.42190358974484, "lon": 72.94747120444603,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 11:50:29", "spd": 40.0, "lat": 32.32882676041947, "lon": 73.01505411144936,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:00:11", "spd": 80.0, "lat": 32.23026893179133, "lon": 73.03170755124157,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:06:46", "spd": 90.0, "lat": 32.14244202185942, "lon": 73.05961972550757,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:15:44", "spd": 100.0, "lat": 31.998163350336682, "lon": 73.10387362016361,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:25:45", "spd": 110.0, "lat": 31.938183050969702, "lon": 73.18564721009915,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:32:22", "spd": 90.0, "lat": 31.923553774864367, "lon": 73.33658418537283,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:40:59", "spd": 95.0, "lat": 31.891350218799513, "lon": 73.61919058050599,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:45:41", "spd": 100.0, "lat": 31.81083456558231, "lon": 73.83256858533532,
        #  "saf": 1, "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:50:43", "spd": 120.0, "lat": 31.626575897942555, "lon": 74.22857388745548,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 43, "ect": 90, "op": 102, "exv": "13230", "dtscc": 18801, "cmv": 13066, "type": 3, "module": 1, "customer": 1},

        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:54:39", "spd": 120.0, "lat": 31.607828613570554, "lon": 74.29688973451475,
        #  "rtp": "1", "ign": "1", "m": 1, "ld": "1", "b": 84.0, "dtc": "0", "ecl": 84, "ect": 85, "op": 102, "exv": "13412", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1, "crd": 1},

        # # DESTINATION
        # # Railway Station Lahore, Lahore Junction, Swami Nagar, Lahore, Punjab, Pakistan
        # {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:59:41", "spd": 0.0, "lat": 31.577833575033726, "lon": 74.33579851985188,
        #  "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1},
        {"id": "358480089486437", "d": "T1.0.0,100,31,1,0,0", "t": "08/16/22 12:59:41", "spd": 0.0, "lat": 31.577833575033726, "lon": 74.33579851985188,
         "saf": 1, "rtp": "1", "ign": "0", "m": 1, "ld": "1", "b": 82.0, "dtc": "0", "ecl": 78, "ect": 85, "op": 102, "exv": "13370", "dtscc": 18791, "cmv": 13164, "type": 3, "module": 1, "customer": 1}
    ]
}

SIMULATED_DATA_STOP_POINT = len(vehicleData.get('map_trail'))
SIMULATED_DATA_START_POINT = 0

# Define a function for the thread
def handleSendingDataToIotHub(threadName, delay):
    deviceID = str(shared_resources.selectedDeviceID)
    shared_resources.selectedDeviceID = shared_resources.selectedDeviceID + 1
    while True:
        if sendDetailsToIoTHub(deviceID):  # Return True when all packets are sent
            break
        time.sleep(delay)  # Add delay between packet sends

def sendDetailsToIoTHub(_deviceID):
    global spd, lat, lon, SIMULATED_DATA_START_POINT, SIMULATED_DATA_STOP_POINT, fuelVol
    data = {}
    data["id"] = _deviceID
    data["d"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['d']
    time_at = datetime.datetime.utcnow()
    data["t"] = time_at.strftime("%m/%d/%y %H:%M:%S")

    try:
        data["lat"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['lat']
        data["lon"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['lon']
        spd = ((vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['spd']) / 1.84)
        data["spd"] = str(round(spd, 2))
        data["ign"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['ign']
        try:
            data["sdf"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['sdf']
        except:
            pass
        try:
            data["stf"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['stf']
        except:
            pass
        try:
            data["saf"] = vehicleData['map_trail'][SIMULATED_DATA_START_POINT]['saf']
        except:
            pass
    except:
        pass

    data["rtp"] = "1"
    data["crd"] = 1
    dataToSend = json.dumps(data)
    SIMULATED_DATA_START_POINT += 1

    if SIMULATED_DATA_START_POINT == SIMULATED_DATA_STOP_POINT:
        print("Last data packet sent. Exiting...")
        return True  # Indicate that this thread is done

    print(dataToSend)
    url = f"http://{PROVISIONER_SERVER}:{PROVISIONER_PORT}/data/iol?&data={dataToSend}"
    payload = {}
    headers = {}
    response = requests.request("GET", url, headers=headers, data=payload)

    if response.status_code > 200:
        print(f"Response: {response.status_code}, Device {_deviceID}, Time {datetime.datetime.now()}")
    fuelVol -= 1
    if fuelVol < 10:
        fuelVol = 100
    return False  # Indicate that the thread is still running


def random_with_N_digits(n):
    range_start = 10 ** (n - 1)
    range_end = (10 ** n) - 1
    return randint(range_start, range_end)

def start_data_packet_thread():
    threads = []
    for x in range(SIMULATED_DEVICE_COUNT):
        threadName = f"Thread of Device {x + 1}"
        print(threadName)
        thread = threading.Thread(target=handleSendingDataToIotHub, args=(threadName, 1))
        threads.append(thread)
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    print("All threads completed. Returning control to Selenium script.")