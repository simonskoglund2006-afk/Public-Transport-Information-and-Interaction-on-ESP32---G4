import json as jsn 
import requests
from secrets import API_KEY
import socket
import network

class TravelFetcher:
    """This class contains fuctions used to fetch travel data from trafiklabb for a specific stop"""
    def __init__(self):
        self.key = API_KEY

    def load_data(self, id, m):
        """This function takes an id that it uses to fetch stop data from the trafiklabb stop lookup api"""
        if m == "d":
            mode = "departures"
        elif m == "a":
            mode = "arrivals"
        else:
            return None

        r = requests.get(f'https://realtime-api.trafiklab.se/v1/{mode}/{id}?key={self.key}')
        data = jsn.loads(r.text)
        r.close()
        return data

    def departures(self, stop_id:str): 
        """Returns relevant departure data for a stop
        provided a stop id by fetching from trafiklab
        """
        relevant_departure_data = []
        departure_data = self.load_data(stop_id, "d")
        for inde in departure_data["departures"]:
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
        return relevant_departure_data if relevant_departure_data != [] else None