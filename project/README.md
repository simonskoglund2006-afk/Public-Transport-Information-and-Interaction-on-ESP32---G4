
# PA1484 – Software Development: Project Group 4
## Introduction
This project is a software for ESP32 that displays live depature data for traffic stops in Karlskrona County, which gives you an
alternative method to the conventional ones. We utilised an ESP32-T4S3, a T-Display-AMOLED, Trafiklab Realtime API, PlatoformIO, LILYGO drivers and microPython.
## Getting started
You need PlatformIO, a LILYGO T4 S3 ESP32-S3, a code editor (for example Visual Studio Code, an USB type-C connection to a computer. Before you start you need a secrets.py in the porject folder containing an API-key for Trafiklab Realtime API, 'WIFI_SSID  = "SSID"', 'WIFI_PASSWORD = "PWD"' where SSID is the network name and PWD is your network passowrd.
Clone the GitHub repo and install PlatformIO. Connect the ESP32 to your computer via a USB and hold the Boot button, click the reset button and then let go off the Boot button to start the upload mode. In PlatformIO go to t4s3-micropython/custom and click 'deploy complete project' to flash the micropython firmware and python application. Click the reset button to start the program. For every change to the python application activate upload mode and use 'flash-python-application'. The application uses and is interacted with a touchscreen.
## Features
- [x] US1.1: As a user, I want to access a settings screen
- [x] US1.2B: As a user, I want to search and select different stops for US1.2B.
- [x] US2.1: As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown.
- [x] US3.1: US3.1: As a user, I want to access a settings screen
- [x] US3.2C: As a user, I want to search and select different stops for US1.2B.
- [x] US3.3: As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown
- [x] US3.4: As a user, I want to save my current settings as the default and have them restored when
the device restarts.
- [x] US3.5: As a user, I want to reset my current settings to the stored default settings
- [x] US4.1: As a user, I want the live departure data to update automatically in 60 seconds.
- [x] US4.2B: As a user, I want to manually refresh the departure data with a button in the settings
screen.
- [x] US4.3: As a user, I want to see the current Wi-Fi connection and live data status on the settings
screen.
- [ ] US5.1: As a user, I want to access a journey selection screen.
- [ ] US5.2B: As a user, I want to search for and select a starting stop and a final destination stop for
US5.3.
- [ ] US5.3B: As a user, I want to see the top matching journey, based on arrival time to the final
destination, that shows the departure time for each intermediate stop where I must change
transportation.
