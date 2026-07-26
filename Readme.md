# Healthcare Logistics & Emergency Triage System - Phase 2

This repository contains the Phase 2 proof of concept implementation for a Healthcare Logistics & Emergency Triage System.

## Project Overview

Phase 2 focuses on building a functional Python system that prioritizes patients using a Max Heap with an aging mechanism and dispatches ambulances using Dijkstra's algorithm on an Adjacency List Graph. It addresses key functionalities such as patient registration, priority queue management, road network modeling, shortest-path routing, and emergency dispatch simulation.

## Contents

- `healthcare_logistics.py`: Python script containing the implementation of `PatientNode`, `TriagePriorityQueue`, `MedicalLogisticsGraph`, and a simulation function `emergency_dispatch_simulation()`.
- `phase2_report.md`: A detailed report outlining the partial implementation, demonstration, challenges faced, and next steps for the project.

## How to Run the Simulation

To run the emergency dispatch simulation:

1.  Ensure you have Python 3 installed.
2.  Open a terminal and navigate to the project directory.
3.  Execute the following command:

    ```bash
    python3 healthcare_logistics.py
    ```

## Key Features Demonstrated

- **Patient Prioritization**: Patients are prioritized based on acuity score and an aging mechanism to prevent starvation.
- **Ambulance Routing**: Shortest paths for ambulance dispatch are calculated using Dijkstra's algorithm.
- **Dynamic Traffic Updates**: The system can adapt to changing road conditions by updating edge weights in the graph.

## Known Issues and Next Steps

- The current `TriagePriorityQueue` re-evaluates all priorities on each extraction. For larger systems, more optimized priority update mechanisms would be necessary.
- The `MedicalLogisticsGraph`'s `update_traffic` method performs a linear scan. For very dense graphs or frequent updates, a more efficient update strategy might be required.
- Future phases will focus on scalability, comprehensive patient attributes, ambulance management, real-time data integration, and a user interface.
