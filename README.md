# 🚦 Traffic Light Control System for Emergency Vehicles Using Arduino

## Overview
Rapid movement of emergency vehicles such as ambulances and fire engines is often hindered by traffic congestion at road intersections. This major project focuses on designing and implementing an intelligent traffic light control system that provides priority passage for emergency vehicles using Arduino and RF communication.

The system dynamically controls traffic signals when an emergency vehicle approaches an intersection, allowing safe and uninterrupted movement while maintaining normal traffic flow during non-emergency conditions.

---

## Objectives
- To minimize delays faced by emergency vehicles at traffic junctions  
- To design an automated traffic signal priority system  
- To override normal traffic signal operation during emergencies  
- To improve road safety and emergency response time  
- To support smart traffic management systems  

---

## System Architecture
The proposed system uses an Arduino Mega 2560 as the main controller. Emergency vehicles are equipped with RF transmitters, while RF receivers are installed at traffic junctions.

When an emergency vehicle approaches the intersection, the RF receiver detects the signal and sends it to the Arduino. The controller then interrupts the normal traffic signal sequence and activates the green signal in the direction of the emergency vehicle. After the vehicle passes, the system resumes normal traffic operation automatically.

A 16×2 LCD is used to display system status and signal information.

---

## Hardware Components
- Arduino Mega 2560  
- RF Transmitter (433 MHz)  
- RF Receiver (433 MHz)  
- HT12E Encoder  
- HT12D Decoder  
- GSM Module  
- Traffic Signal LEDs  
- 16×2 LCD Display  
- Power Supply Unit  
- Connecting Wires and Breadboard  

---

## Software Tools
- Arduino IDE  
- Embedded C / Arduino Programming  

---

## Working Methodology

### Normal Operation
- Traffic lights operate in a fixed cyclic sequence  
- Each direction receives green, yellow, and red signals for a preset duration  

### Emergency Operation
- Emergency vehicle transmits RF signal  
- RF receiver detects the signal at the junction  
- Arduino overrides normal signal timing  
- Green signal is activated in the emergency vehicle direction  
- System returns to normal operation after clearance  

---

## Project Images

### Hardware Setup
![Hardware Setup](images/hardware_setup.jpg)

### System Output / Signal Indication
![System Output](images/system_output.jpg)

---

## Project Report
[Full Project Report (PDF)](report/Traffic_Light_Control_System_Report.pdf)

---

## Project Structure
- src/       → Control logic (Python)
- hardware/  → Hardware details
- report/      → Project report
- images/      → project images

---

## Applications
- Emergency vehicle priority systems  
- Intelligent traffic signal control  
- Smart city transportation solutions  
- Urban traffic management systems  

---

## Future Scope
- Integration with GPS-based emergency vehicle detection  
- IoT-enabled traffic monitoring  
- Real-time traffic density analysis  
- Centralized traffic control using cloud platforms  

---

## Academic Details
- **Project Type:** B.Tech Major Project  
- **Branch:** Electronics and Communication Engineering  
- **University:** JNTU Hyderabad  
- **Institution:** Anurag Engineering College  

---

## Conclusion
The Traffic Light Control System for Emergency Vehicles provides a practical and efficient solution to reduce response time during emergencies. By integrating Arduino-based control with wireless communication, the system enhances traffic efficiency and supports the development of intelligent transportation infrastructure suitable for smart cities.