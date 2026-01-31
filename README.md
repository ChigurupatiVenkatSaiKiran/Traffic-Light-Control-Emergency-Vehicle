# Traffic Light Control System for Emergency Vehicles

## Overview
This project implements an intelligent traffic light control system
that provides priority to emergency vehicles such as ambulances and
fire trucks. The system reduces delay at traffic intersections by
automatically controlling signal timings when an emergency vehicle
approaches.

The project was developed as a B.Tech major project in Electronics
and Communication Engineering and later structured for GitHub as part
of higher studies and placement preparation.

## Problem Statement
Conventional traffic signal systems do not provide priority to
emergency vehicles, which can cause critical delays during peak
traffic conditions.

## Proposed Solution
An emergency vehicle transmits a wireless signal to the traffic
junction. The traffic controller receives this signal and
automatically switches the traffic light to green in the required
direction, allowing safe and quick passage.

## Technologies Used
- Arduino Mega 2560
- RF Transmitter and Receiver
- GSM Module
- Python (logic simulation & visualization)
- Embedded C (Arduino)
- LEDs and LCD Display

## System Workflow
1. Emergency vehicle activates RF transmitter
2. Receiver at traffic junction detects signal
3. Controller identifies direction of emergency
4. Traffic signal is pre-empted
5. Green signal is provided until vehicle passes
6. System returns to normal mode

## Project Images

### Hardware Setup
![Hardware Setup](images/hardware_setup.jpg)

### System Output / Signal Indication
![System Output](images/system_output.jpg)

## Project Structure
- src/       → Control logic (Python)
- hardware/  → Hardware details
- docs/      → Project report
- demo/      → Demo information

## Project Report
The complete project report is available in the `docs` folder:

- **Major_Project_Report.pdf**

## Future Enhancements
- AI-based traffic density estimation
- Computer vision for vehicle detection
- IoT-based centralized traffic monitoring

## Project Type
B.Tech Major Project  
Department of Electronics and Communication Engineering