# Weather & Packing Assistant

#### Video Demo: https://youtu.be/QjaOZlZOLyU

#### Description:

A command-line Python application that retrieves the current weather for a city and creates a practical packing list based on the temperature and weather conditions.

## Features

- **Live weather data:** Retrieves current weather information from [wttr.in](https://wttr.in/) in JSON format.
- **Temperature-based recommendations:** Suggests clothing according to the current temperature in Celsius.
- **Weather-based recommendations:** Adds items such as an umbrella or insulated boots when rain or snow is expected.
- **Colored terminal dashboard:** Uses Colorama to make the output easier to read.
- **Basic error handling:** Handles empty city names, unsuccessful requests, invalid locations, and unexpected response data.

## Requirements

- Python 3.10 or later
- An internet connection

## Dependencies

- `requests` — sends HTTP requests to the weather service.
- `colorama` — adds colored text to the terminal.

## Installation

1. Clone or download this project.
2. Open a terminal in the project directory.
3. (Optional but recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
