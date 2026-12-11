# water-treatment-ot-security
# Securing Operational Technology within Water Systems

## Project Overview

This project demonstrates a virtual operational technology (OT) laboratory simulating a water treatment system. It explores how unauthorized Modbus TCP activity can affect simulated PLC operations and how monitoring and alert functionality can help identify changes in system behavior.

## Laboratory Components

- **OpenPLC Runtime:** Simulates the water treatment PLC and its control logic.
- **Node-RED:** Provides a dashboard for monitoring tank level, pump status, valve status, and security alerts.
- **Kali Linux:** Used to conduct simulated Modbus TCP security scenarios.
- **Wireshark:** Used to capture and examine network traffic.
- **Python:** Used for Modbus TCP reconnaissance and attack simulations.

## Simulated Security Scenarios

1. Unauthorized Modbus read activity.
2. Unauthorized Modbus write activity.
3. Repeated unauthorized write activity.

## Repository Contents

- `water_treatment_plc.st`: OpenPLC Structured Text control program.
- `NodeRED_Flow.json`: Exported Node-RED monitoring dashboard flow.
- Python scripts: Modbus TCP reconnaissance, read, write, and repeated-write simulations.

## Important Safety Notice

This project is intended for educational use in an isolated virtual laboratory. The Node-RED flow includes an automated simulated attack sequence that repeats every 30 seconds. Review and disable this trigger before importing and deploying the flow in another environment.

## Project Purpose

The laboratory demonstrates representative OT security scenarios in a simulated water treatment environment and supports discussion of monitoring, incident response, and cybersecurity training gaps.
