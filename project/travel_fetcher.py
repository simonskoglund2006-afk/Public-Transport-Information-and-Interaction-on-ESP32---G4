import json as jsn 
import requests
from secrets import API_KEY

class TravelFetcher:

    '''This class contains fuctions used to fetch travel data from trafiklabb for a specific stop'''
    def __init__(self):
        self.key = API_KEY

    def load_data(self, id, m):
        '''This function takes an id that it uses to fetch stop data from the trafiklabb stop lookup api'''
        if m == "d":
            mode = "departures"
        elif m == "a":
            mode = "arrivals"
        else:
            return None
        
        data = jsn.loads(requests.get(f'https://realtime-api.trafiklab.se/v1/{mode}/{id}?key={self.key}').text)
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
                "Canceled" : status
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
            # 2026-12-10T15:15:15
            transport = inde["route"]["transport_mode"]
            relevant_arrival_data.append({"departure_time" : time, "transport_mode" : transport, "line" : line})
        return relevant_arrival_data if relevant_arrival_data != [] else None   # returns relevant departure data

    #def line_lookup(self, trip_id:str):
    #    data = jsn.loads(request.get(https://realtime-api.trafiklab.se/v1/trips/{trip_id}/{start_date}?key={self.key}))
    
def main():
    df = travel_fetcher()
    df.departures("Kungsplan")

if __name__ == "__main__":
    main()