Types of testing used:
We have only used manual testing for this project as we are all more familiar with manual rather than automatic. However we checked the formatting of the code automatically with pep8.
# Unit Testing (Testing each specific function)

### settings.py
    Used load() with and without settings.json file to make sure it only generate a new one when needed and in the right format, a corrupt json file was also used making sure it would generate a new one in those cases
    is_valid() was called with and without correctly formatted ‘settings’, ‘TRANSPORT_TYPES’, ‘KARLSKRONA_JSON’ and “dark_mode” to see if it became True and False correctly in the different scenarios.
    Called save() to see if it returned False given a current_settings that does not pass is_valid(). It was also called with one that does pass is_valid() to see if it correctly overwrote settings.json and returned True. Was also tested with a corrupted and missing settings.json file to make sure it returns False in those scenarios

### config.py
    Printed out the value for KARLSKRONA_JSON when Karlskrona.json existed to make sure it consisted of the data in the right format. Made sure it also printed the error when Karlskrona.json was missing or faulty.

### gui.py
    nearest_match() tested in a different file using different lists that varied from empty to all 545 stops in Karlskrona.json, and several different queries to make sure it returns all strings that begin with the query and all that contains the query in that order.
    to_ascii() was tested in a separate file with the letters ÅåÄäÖöØøÆ to make sure they were converted to a, o and ae respectively.


### travel_fetcher.py
    Tested the load_data() by calling the function with a handful of different stop_ids and printing
    out the data it returned into a terminal. The data was then double checked with other sources and by making the api call
    manually in a browser. Tested the departures() function by iterating through each departure and extracted the desired values
    from raw data provided through the load_data() into a list called relevant_departure_data. The list was then printed into a 
    terminal where we double checked it with the raw data.


# Integration Testing (Fileopening)

### Karlskrona.json:
    
    Before integrating the opening of karlskrona.json into the gui file we tested if we could open it in the travel_fetcher.py file.
    We found a bug when implementing all data from karlskrona.json in the GUI.
    Python and Micropython parses file paths for opening files differently, which raises an error when compiling which we promptly fixed.
### settings.py and config.py:
    When testing settings.py we printed the constants from config.py to a terminal making sure the constants were the same
### config.py, GUI.py and travel_fetcher.py
    Tested if fetch_live() correctly list departures by utilising departures() from travel_fetcher.py and KARLSKRONA_JSON from config.py.         Function was called in terminal with different stop names and the return value was compared with a direct api call.
    


# System Testing (Hardware/Software GUI)

## Manual testing table
|:----------------------------------------------------:|:----------------------------------------------------------------------:|:------:|
|                     Testing steps                    |                                Expected                                | Result |
|:----------------------------------------------------:|:----------------------------------------------------------------------:|:------:|
| Swipe from right to left when on introduction screen |     The screen slides from introduction screen to departures screen    |  Pass  |
|                                                      |                                                                        |        |
|  Swipe from right to left when on departures screen  |       The screen slides from departures screen to settings screen      |  Pass  |
|                                                      |                                                                        |        |
|                Clicked on the dropdown               |             Expected to show ‘ALL’, ‘TRAIN’, ‘BOAT’, ‘BUS’             |  Pass  |
|                                                      |                                                                        |        |
|             Clicked on the settings icon             |                       To open the settings screen                      |  Pass  |
|                                                      |                                                                        |        |
|               Clicked on search textbox              |                       Keyboard pops up from below                      |  Pass  |
|                                                      |                                                                        |        |
|           Clicked on keyboard letterkey 'a'          |            The text in textbox adds an ‘a’ to the end of it            |  Pass  |
|                                                      |                                                                        |        |
| Clicked on keyboard keys ‘b’, ‘e’, ‘r’ in succession | The textbox is set to ‘ber’ and all stops starting with ‘ber’ shows up |  Pass  |
|                                                      |                                                                        |        |
|             Clicked on “Dark mode” button            |              Expected the screens to change into dark mode             |  Pass  |
|                                                      |                                                                        |        |
|             Clicked “Save default” button            |      ‘Saved’ is shown and the settings are saved between restarts      |  Pass  |
|                                                      |                                                                        |        |
|               Clicked “Restore” button               |               The text “Restored” is shown on the screen               |  Pass  |
|                                                      |                                                                        |        |
|              Clicked on “Refresh” button             |                     Refreshes the departure screen                     |  Pass  |
|                                                      |                                                                        |        |
|       Clicked on recommended stops from search       |          ESP is starting to fetch live data from selected stop         |  pass  |
|                                                      |                                                                        |        |
|            Turned off wifi and clicked refresh       |                     The error message should appear                    |  pass  |
|                                                      |                                                                        |        |
|:----------------------------------------------------:|:----------------------------------------------------------------------:|:------:|



# Acceptance Testing (Client's needs are met)
    We ran through the list of userstories for MVP and checked them off one by one in 
    order to make sure all of them were fullfilled (US1.1 to US4.3)
