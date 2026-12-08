from project import parse_weather, generate_packing_list


def test_parse_weather():
    # Construct a minimal mock JSON data dictionary structure
    mock_data = {
        "current_condition": [
            {"temp_C": "22", "weatherDesc": [{"value": "Partly Cloudy"}]}
        ]
    }
    temp, condition = parse_weather(mock_data)
    assert temp == 22.0
    assert condition == "partly cloudy"


def test_generate_packing_list_cold():
    # Test extreme freezing conditions
    tips = generate_packing_list(5.0, "clear sky")
    assert "Heavy Winter Coat" in tips
    assert "Gloves" in tips
    assert "T-Shirt" not in tips


def test_generate_packing_list_rainy():
    # Test rainy/wet atmospheric parameters
    tips = generate_packing_list(25.0, "heavy torrential rain")
    assert "Umbrella" in tips
    assert "Waterproof Boots" in tips
    assert "T-Shirt" in tips  # Hot but rainy
