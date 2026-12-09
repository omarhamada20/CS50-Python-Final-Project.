from unittest.mock import patch, Mock
from project import (
    fetch_weather,
    parse_weather,
    generate_packing_list,
    display_dashboard,
)


def test_fetch_weather():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = '{"current_condition": [{"temp_C": "20"}]}'
    mock_response.json.return_value = {"current_condition": [{"temp_C": "20"}]}

    with patch("project.requests.get", return_value=mock_response) as mock_get:
        data = fetch_weather("New York")
        assert data == {"current_condition": [{"temp_C": "20"}]}
        mock_get.assert_called_once()

    # Test unknown location handling
    unknown_response = Mock()
    unknown_response.status_code = 200
    unknown_response.text = "Unknown location; please try again"
    with patch("project.requests.get", return_value=unknown_response):
        assert fetch_weather("InvalidCityXYZ") is None


def test_parse_weather():
    mock_data = {
        "current_condition": [
            {"temp_C": "22", "weatherDesc": [{"value": "Partly Cloudy"}]}
        ]
    }
    assert parse_weather(mock_data) == (22.0, "partly cloudy")
    assert parse_weather({}) is None


def test_generate_packing_list():
    cold_tips = generate_packing_list(5.0, "clear sky")
    assert "Heavy Winter Coat" in cold_tips
    assert "Gloves" in cold_tips
    assert "T-Shirt" not in cold_tips

    rainy_tips = generate_packing_list(25.0, "heavy torrential rain")
    assert "Umbrella" in rainy_tips
    assert "Waterproof Boots" in rainy_tips
    assert "T-Shirt" in rainy_tips


def test_display_dashboard(capsys):
    display_dashboard("Cairo", 28.0, "sunny", ["ID and Wallet", "T-Shirt"])
    captured = capsys.readouterr()
    assert "CAIRO" in captured.out
    assert "28.0°C" in captured.out
    assert "Sunny" in captured.out
    assert "[ ] T-Shirt" in captured.out 
