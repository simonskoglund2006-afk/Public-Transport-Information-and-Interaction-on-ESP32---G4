import sys
import time
import network
from secrets import WIFI_SSID, WIFI_PASSWORD
from board_lvgl import start_board
from debug_log import log
from gui import GUI

def show_error(text):
    import lvgl as lv
    label = lv.label(lv.screen_active())
    label.set_text(text[:300])                      # text first, so something always shows
    label.set_style_text_color(lv.color_hex(0xFF0000), 0)
    label.set_width(580)
    label.align(lv.ALIGN.TOP_LEFT, 10, 10)
    try:
        label.set_long_mode(lv.label.LONG.WRAP)     # name differs between LVGL versions
    except Exception:
        pass
# def wifi_diagnostics():
#     'Checks Wi-Fi and DNS, logs the result and returns it as a list of lines'
#     import socket
#     lines = []
#     def note(msg):
#         log(msg)
#         lines.append(msg)

#     station = network.WLAN(network.STA_IF)
#     names = {getattr(network, n): n for n in dir(network) if n.startswith("STAT")}
#     s = station.status()
#     note("Status: %s (%s)" % (s, names.get(s, "unknown")))

#     if station.isconnected():
#         note("RSSI: %s dBm" % station.status("rssi"))
#         note("DNS server: %s" % station.ifconfig()[3])
#         try:
#             addr = socket.getaddrinfo("realtime-api.trafiklab.se", 443)[0][-1]
#             note("DNS OK: %r" % (addr,))
#         except OSError as e:
#             note("DNS FAILED: %r" % (e,))
#     else:
#         station.disconnect()
#         found = False
#         try:
#             for ssid, bssid, channel, rssi, auth, hidden in station.scan():
#                 if ssid == WIFI_SSID.encode():
#                     found = True
#                     note("Seen: ch %d, RSSI %d dBm, auth %d" % (channel, rssi, auth))
#         except OSError as e:
#             note("Scan failed: %r" % (e,))
#         if not found:
#             note("'%s' NOT visible" % WIFI_SSID)
#     return lines

class Application:
    def __init__(self):
        self.display, self.touch, self.handler = start_board()
        self.gui = GUI()
        self.connect_wifi()
        # show_error("\n".join(wifi_diagnostics()))         # temporary, remove when Wi-Fi is sorted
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
    sys.print_exception(error)
    show_error(f"FAILED: {repr(error)}")