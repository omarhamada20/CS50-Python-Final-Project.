# Live Terminal Weather Visualizer & Packing Assistant

#### Video Demo: <URL HERE>

#### Description:
The **Live Terminal Weather Visualizer & Packing Assistant** is a command-line interface (CLI) application built in Python for the CS50P final project. The tool addresses a common real-world problem: helping travelers and commuters decide what to wear or pack based on real-time atmospheric conditions. Instead of requiring users to look up the forecast and manually calculate their gear needs, this application dynamically connects to a live meteorological data engine, extracts core climate statistics, maps them against physical clothing constraints, and renders a visually engaging, color-coded ASCII dashboard right inside the terminal emulator.

### Core Architecture & Implementation
The application's structural design relies heavily on modularity and functional segregation. By dividing the core tasks across separate, highly specialized functions, the codebase remains clean, easy to test, and extensible.

1. **`main` Execution Loop:** 
   Acts as the central orchestrator. It manages the runtime pipeline by taking user text inputs, running basic validation checks to prevent empty submissions, passing information down the stream, and gracefully handling potential exceptions or network failures using Python's built-in `sys.exit`.

2. **Network Connection (`fetch_weather`):**
   This function interfaces with the open-source `wttr.in` weather engine. To maximize reliability, it cleans the user input by replacing whitespace blocks with standard HTTP plus signs (`+`), allowing multi-word cities (e.g., "New York" or "San Francisco") to parse safely without breaking the request URL. It implements a 5-second `timeout` barrier to handle slow connections or server-side delays and scans the raw string body for text warnings like `"Unknown location"` before executing JSON decoding.

3. **Data Parsing & Extraction (`parse_weather`):**
   Receives the raw JSON dictionaries. It isolates nested properties within the `current_condition` cluster, extracting the numeric values for temperature in Celsius and pulling out specific textual tags indicating weather status (such as cloudy, rainy, or clear).

4. **Constraint Programming (`generate_packing_list`):**
   The logical core of the system. It processes the temperature and weather text against conditional statements. If the temperature drops below absolute limits, it automatically appends thermal layers (like coats or beanies) to an array. Simultaneously, it applies string matching to detect moisture-heavy conditions like "shower" or "drizzle," automatically suggesting waterproofing equipment.

5. **Terminal Rendering (`display_dashboard`):**
   Utilizes the third-party `colorama` library to alter the presentation layer based on weather profiles. Hot days or sunny skies trigger warm yellow terminal styles, freezing temperatures flash high-contrast cyan, and wet conditions override the layout to clear blue borders, optimizing the visual experience for the final 3-minute video walkthrough.

### Project Files Overview
* **`project.py`**: The primary executable module hosting the `main` driver, parsing loops, external api communication logic, and terminal layout definitions.
* **`test_project.py`**: The validation suite. It utilizes `pytest` alongside custom mock data structures to thoroughly test algorithmic transformations and threshold constraints without executing real network requests.
* **`requirements.txt`**: A small package list defining the exact dependencies (`requests`, `colorama`, and `pytest`) needed to recreate the virtual runtime environment smoothly.

### Testing Methodology
The test script isolates components by feeding them predictable dictionaries mimicking the structure of `wttr.in`. By separating logic from active internet access, `pytest` evaluates how the system handles hot climates, torrential rains, sub-zero winters, or broken edge cases immediately and reliably.

# CS50-Python-Final-Project.
