# tests/test_sensor.py
def read_temperature():
    with open("../src/sensor_data.txt", "r") as f:
        return float(f.read())

def test_temperature_range():
    temp = read_temperature()
    assert 20.0 <= temp <= 30.0, f"Temperature out of range: {temp}"

if __name__ == "__main__":
    import pytest
    pytest.main([__file__])
