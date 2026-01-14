# Embedded Linux Mini Project

## Project Overview

This mini project simulates an **Embedded Linux environment** using Python and C++ without real hardware. It demonstrates a typical workflow for an Embedded Linux Engineer, including:

* Simulated sensors (temperature, humidity, button)
* Embedded C++ program reading sensor data
* Automated tests using Python + pytest
* Professional project structure and documentation

This project is designed for learning and showcasing skills for junior Embedded Linux positions.

---

## Project Structure

```
EmbeddedLinuxProject/
├─ src/                 # Embedded C++ code
│   ├─ main.cpp
│   ├─ sensor_interface.cpp
│   └─ sensor_interface.h
├─ sensors/             # Simulated sensors
│   ├─ temperature.txt
│   ├─ humidity.txt
│   └─ button.txt
├─ tests/               # Python tests and simulator
│   ├─ sensor_simulator.py
│   └─ test_sensors.py
├─ include/             # Header files if needed
├─ docs/                # Diagrams and documentation
│   └─ architecture.png
├─ build/               # Build directory
└─ CMakeLists.txt       # CMake build file
```

---

## Requirements

* Ubuntu Linux VM
* C++ Compiler (g++)
* CMake
* Python 3
* Pytest (`pip3 install pytest`)

---

## Setup Instructions

1. **Clone or create the project structure**.
2. **Prepare sensors folder**:

```bash
cd EmbeddedLinuxProject/sensors
touch temperature.txt humidity.txt button.txt
```

3. **Build the C++ project**:

```bash
cd ~/EmbeddedLinuxProject/build
cmake ..
make
```

4. **Simulate sensor data**:

```bash
cd ~/EmbeddedLinuxProject/tests
python3 sensor_simulator.py
```

This will generate random values in `sensors/*.txt`.

5. **Run the embedded C++ program**:

```bash
cd ~/EmbeddedLinuxProject/build
./main
```

You should see output like:

```
Temperature: 25.53 °C
Humidity: 52.1 %
Button: 1
```

6. **Run automated tests**:

```bash
cd ~/EmbeddedLinuxProject/tests
python3 test_sensors.py
```

Tests will verify that the sensor values are within expected ranges.

---

## Workflow Description

1. **Sensor Simulator (Python)**: Generates random sensor data in `sensors/*.txt`.
2. **Embedded C++ Program**: Reads the sensor data and displays it.
3. **Python Tests**: Check that the sensor values are valid.
4. **Documentation**: Diagram in `docs/architecture.png` illustrates the workflow.

```
[Sensor Simulator (Python)] --> [sensors/*.txt] --> [C++ Program] --> [Console/Logs]
                                              \
                                               --> [Python Tests Pytest]
```

---

## Learning Outcomes

* Understanding of Embedded Linux workflow
* Modular C++ design for sensor reading
* Test-driven development using Python + pytest
* Project structure and documentation ready for CV or GitHub

---

## Optional Enhancements

* Add more simulated sensors
* Extend C++ program with logic (e.g., alerts if thresholds exceeded)
* Integrate with QEMU to simulate ARM SoC
* Use Yocto to build custom Linux images

---

## Author

Takwa — Embedded Linux Mini Project Simulation

