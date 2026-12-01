import json as jsn 
import requests
from secrets import API_KEY
import socket
import network

class TravelFetcher:
    '''This class contains fuctions used to fetch travel data from trafiklabb for a specific stop'''
    def __init__(self):
        self.key = API_KEY


    # def check_dns(self):
    #     wlan = network.WLAN(network.STA_IF)

    #     print("WiFi connected:", wlan.isconnected())
    #     print("Network config:", wlan.ifconfig())

    #     try:
    #         result = socket.getaddrinfo(
    #             "realtime-api.trafiklab.se", 443
    #         )
    #         print("DNS successful:", result)
    #         return True

    #     except OSError as e:
    #         print("DNS failed:", e)
    #         return False

    def load_data(self, id, m):
        '''This function takes an id that it uses to fetch stop data from the trafiklabb stop lookup api'''
        if m == "d":
            mode = "departures"
        elif m == "a":
            mode = "arrivals"
        else:
            return None

        # if not self.check_dns():
        #     raise OSError("DNS lookup failed")
        
        r = requests.get(f'https://realtime-api.trafiklab.se/v1/{mode}/{id}?key={self.key}')
        data = jsn.loads(r.text)
        r.close()
        return data

    def departures(self, stop_id:str): 
        '''Returns relevant departure data for a stop with the use of a provided stop id from trafiklabb'''
        relevant_departure_data = []
        departure_data = self.load_data(stop_id, "d")
        for inde in departure_data["departures"][:5]:
            direction = inde["route"]["direction"]
            line = inde["route"]["designation"]
            time = inde["realtime"]
            transport = inde["route"]["transport_mode"]
            status = inde["canceled"]
            relevant_departure_data.append({
                "route_direction" : direction,
                "departure_time" : time, 
                "transport_mode" : transport,
                "line" : line,
                "canceled" : status
            })
            print(relevant_departure_data)
        return relevant_departure_data if relevant_departure_data != [] else None   # returns relevant departure data

    def arrivals(self, stop_id:str):
        '''Returns relevnt arrival data for a stop with the use of a provided stop id from trafiklabb'''
        relevant_arrival_data = []
        arrivals_data = self.load_data(stop_id, "a")
        for inde in arrivals_data["arrivals"]:
            line = inde["route"]["designation"]
            time = inde["realtime"]
            transport = inde["route"]["transport_mode"]
            relevant_arrival_data.append({"departure_time" : time, "transport_mode" : transport, "line" : line})
        return relevant_arrival_data if relevant_arrival_data != [] else None   # returns relevant departure data

    #def line_lookup(self, trip_id:str):
    #    data = jsn.loads(request.get(https://realtime-api.trafiklab.se/v1/trips/{trip_id}/{start_date}?key={self.key}))