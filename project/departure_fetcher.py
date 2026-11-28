class Departure_fetcher:

    '''This class contains fuctions used to fetch departure data from trafiklabb for a specific stop within karlskrona kommun'''
    def __init__(self):
        with open("Karlskrona.json", encoding="utf-8") as f:
            self.data = jsn.load(f)
        with open("secrets.txt", "r") as k:
            self.key = k.read()

    def load_data(self, id):
        '''This function takes an id that it uses to fetch stop data from the trafiklabb stop lookup api'''
        dp = jsn.loads(requests.get(f'https://realtime-api.trafiklab.se/v1/departures/{id}?key={self.key}').text)
        return dp
    
    def print_data(self, text): 
        '''Prints data in Karlskrona.json'''
        print(text, "-", self.data[text])
    

    def departures(self, origin:str): 
        '''This function forwards an id provided by the search_stop_id fuction to the load_data function in order to fetch departure data for a specific stop. Takes a string that gets forwarded to the search_stop_id fuction. Update'''
        relevant_departure_data = []
        stop_id = self.data[origin]
        departure_data = self.load_data(stop_id)
        for inde in departure_data["departures"][:5]:
            direction = inde["route"]["direction"]
            line = inde["route"]["designation"]
            time = inde["realtime"]
            transport = inde["route"]["transport_mode"]
            status = inde["canceled"]
            relevant_departure_data.append({"route_direction" : direction, "departure_time" : time, "transport_mode" : transport, "line" : line, "Canceled" : status})
            print(relevant_departure_data)
        return relevant_departure_data if relevant_departure_data != [] else None   # returns relevant departure data
        
        
        ## OLD CODE
        # relevant_departure_data = []
        # for index in self.data.values():
        #     if index["stop_name"].lower() == origin.lower():
        #         departure_data = self.load_data(index["stop_id"])
        #         for inde in departure_data["departures"]:
        #             direction = inde["route"]["direction"]
        #             line = inde["route"]["designation"]
        #             time = inde["realtime"]
        #             transport = inde["route"]["transport_mode"]
        #             status = inde["canceled"]
        #             relevant_departure_data.append({"route_direction" : direction, "departure_time" : time, "transport_mode" : transport, "line" : line, "Canceled" : status})
        #         return relevant_departure_data # returns relevant departure data
        # return None

def main():
    df = Departure_fetcher()
    df.departures("Kungsplan")

if __name__ == "__main__":
    main()