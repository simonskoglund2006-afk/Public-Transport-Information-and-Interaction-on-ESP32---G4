import sys
import time
import network
import json as jsn
import requests
from board_lvgl import start_board
from debug_log import log
from gui import GUI
from secrets import WIFI_SSID, WIFI_PASSWORD
import json

with open('Karlskrona.json', "r") as f:
    KARLSKRONA_JSON = json.load(f)
class Application:
    def __init__(self):
        self.display, self.touch, self.handler = start_board()
        self.gui = GUI(KARLSKRONA_JSON)
        self.connect_wifi()
        self.gui.update_status()
        log("student application ready")

    @staticmethod
    def connect_wifi():
        'Function: Connects to WiFi'
        log("connecting to Wi-Fi SSID: " + WIFI_SSID)
        station = network.WLAN(network.STA_IF)
        station.active(True)
        station.connect(WIFI_SSID, WIFI_PASSWORD)
        started = time.ticks_ms()
        while (not station.isconnected() and
               time.ticks_diff(time.ticks_ms(), started) < 15_000):
            time.sleep_ms(250)
        log("Wi-Fi connected" if station.isconnected()
            else "Wi-Fi could not connect (timeout)")

try:
    app = Application()
except Exception as error:
    log("FATAL: %r" % (error,))
    sys.print_exception(error)
    raise
