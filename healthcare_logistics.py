import heapq
import time
import math

class PatientNode:
    def __init__(self, patient_id, acuity_score, arrival_time, location):
        self.patient_id = patient_id
        self.acuity_score = acuity_score
        self.arrival_time = arrival_time
        self.location = location
        self.waiting_time = 0

    def calculate_priority(self, current_time, aging_factor=0.1):
        """
        Calculate dynamic priority using acuity score and an aging mechanism.
        Priority = Acuity Score + (Aging Factor * Waiting Time)
        """
        self.waiting_time = current_time - self.arrival_time
        return self.acuity_score + (aging_factor * self.waiting_time)

    def __lt__(self, other):
        # Max-heap implementation using heapq (which is a min-heap)
        # We store negative priority to simulate max-heap
        return False # Handled by TriagePriorityQueue

class TriagePriorityQueue:
    def __init__(self, aging_factor=0.1):
        self.heap = []
        self.aging_factor = aging_factor

    def insert_patient(self, patient, current_time):
        priority = patient.calculate_priority(current_time, self.aging_factor)
        # Store as (-priority, patient) for max-heap behavior
        heapq.heappush(self.heap, (-priority, time.time(), patient))

    def extract_highest_priority(self, current_time):
        if not self.heap:
            return None
        
        # Refresh all priorities (Aging Mechanism)
        temp_list = []
        while self.heap:
            _, _, p = heapq.heappop(self.heap)
            new_priority = p.calculate_priority(current_time, self.aging_factor)
            temp_list.append((-new_priority, p.arrival_time, p))
        
        for item in temp_list:
            heapq.heappush(self.heap, item)
            
        return heapq.heappop(self.heap)[2]

class MedicalLogisticsGraph:
    def __init__(self):
        self.adj_list = {}

    def add_location(self, name):
        if name not in self.adj_list:
            self.adj_list[name] = []

    def add_road(self, u, v, weight):
        self.add_location(u)
        self.add_location(v)
        self.adj_list[u].append((v, weight))
        self.adj_list[v].append((u, weight))

    def update_traffic(self, u, v, new_weight):
        """Update road weight to simulate traffic changes."""
        for i, (neighbor, weight) in enumerate(self.adj_list[u]):
            if neighbor == v:
                self.adj_list[u][i] = (v, new_weight)
                break
        for i, (neighbor, weight) in enumerate(self.adj_list[v]):
            if neighbor == u:
                self.adj_list[v][i] = (u, new_weight)
                break

    def dijkstra(self, start_node):
        distances = {node: float('infinity') for node in self.adj_list}
        distances[start_node] = 0
        pq = [(0, start_node)]
        previous_nodes = {node: None for node in self.adj_list}

        while pq:
            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.adj_list[current_node]:
                distance = current_distance + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous_nodes[neighbor] = current_node
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances, previous_nodes

    def get_shortest_path(self, start, end):
        distances, previous_nodes = self.dijkstra(start)
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous_nodes[current]
        path.reverse()
        return path, distances[end]

def emergency_dispatch_simulation():
    print("--- Healthcare Logistics & Emergency Triage System Simulation ---")
    
    # 1. Initialize Graph (City Road Network)
    city_map = MedicalLogisticsGraph()
    city_map.add_road("Hospital", "Zone A", 5)
    city_map.add_road("Hospital", "Zone B", 10)
    city_map.add_road("Zone A", "Zone C", 3)
    city_map.add_road("Zone B", "Zone C", 2)
    city_map.add_road("Zone C", "Emergency Site", 4)
    
    print("Initial City Map Created.")

    # 2. Initialize Triage Queue
    triage = TriagePriorityQueue(aging_factor=2.0)
    current_time = 0
    
    # 3. Patient Registration
    p1 = PatientNode("P001", acuity_score=5, arrival_time=0, location="Zone A")
    p2 = PatientNode("P002", acuity_score=9, arrival_time=2, location="Zone B")
    p3 = PatientNode("P003", acuity_score=2, arrival_time=0, location="Zone C")
    
    triage.insert_patient(p1, current_time=2)
    triage.insert_patient(p2, current_time=2)
    triage.insert_patient(p3, current_time=2)
    
    print(f"Registered 3 patients at T=2.")

    # 4. Simulate time passing and aging
    current_time = 10
    print(f"\nSimulating dispatch at T={current_time}...")
    
    # Extract highest priority patient
    top_patient = triage.extract_highest_priority(current_time)
    print(f"Dispatched ambulance for: {top_patient.patient_id} (Acuity: {top_patient.acuity_score}, Wait: {top_patient.waiting_time})")

    # 5. Route calculation using Dijkstra
    path, travel_time = city_map.get_shortest_path("Hospital", top_patient.location)
    print(f"Shortest route to {top_patient.location}: {' -> '.join(path)} (Estimated Travel Time: {travel_time})")

    # 6. Simulate traffic update
    print("\nTRAFFIC UPDATE: Heavy congestion on Hospital -> Zone B.")
    city_map.update_traffic("Hospital", "Zone B", 50)
    
    # Recalculate route for another patient
    p2_path, p2_time = city_map.get_shortest_path("Hospital", "Zone B")
    print(f"New shortest route to Zone B: {' -> '.join(p2_path)} (New Estimated Travel Time: {p2_time})")

if __name__ == "__main__":
    emergency_dispatch_simulation()
