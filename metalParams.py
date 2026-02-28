# coding=utf-8
# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import time
import requests
from addict import Dict


class MetalParams:
    IP = "10.0.0.8"
    PASS = "http://admin:admin@"
    COMMAND = "/econet/regParams"

    def __init__(self, kwargs=None):
        print("Utworzy▒em obiekt")
        # super(MetalParams, self).__init__(**kwargs)
        self.data = None
        self.url = self.PASS + self.IP + self.COMMAND

    def get_json(self):
        r = requests.get(self.url, timeout=3)
        self.data = Dict(r.json())

    def read_json(self):
        self.get_json()
        mode = int(self.data.curr['mode'])
        status_mapping = {
            0: "OFF ",
            2: "ROZP ",
            3: "PRACA ",
            4: "NADZ ",
            5: "POST ",
            8: "ALARM ",
            12: "STABI ",
            14: "TEST "
        }

        boiler_status = status_mapping.get(mode, "???")
        exhaust_temperature = str(int(self.data.curr['tempFlueGas']))
        outdoor_temperature = str(int(self.data.curr['tempExternalSensor']))
        cwu_temperature = str(int(self.data.curr['tempCWU']))
        boiler_temperature = str(int(self.data.curr['tempCO']))
        thermostat_state = self.data.curr['thermostat']
        co_pump_state = self.data.curr['pumpCOWorks']
        mix1_pump_state = self.data.curr['mixerPumpWorks1']
        mix2_pump_state = self.data.curr['mixerPumpWorks2']
        cwu_pump_state = self.data.curr['pumpCWUWorks']

        boiler_params = {
            "STATUS": boiler_status,
            "EXHAUST_TEMP": exhaust_temperature,
