import numpy as np

def calculate_distance(cities, individual):
    total_distance = 0
    print("Lộ trình:", " -> ".join(map(str, individual)), "->", individual[0])
    for i in range(len(individual)):
        start_city = individual[i]
        end_city = individual[(i + 1) % len(individual)]
        # Ví dụ i = 0 thì start = 0 và end = 1 
        # Ví dụ i = 3 thì start = 2 và end = 0
        # Tính khoảng cách
        dist = np.linalg.norm(cities[start_city] - cities[end_city])
        total_distance += dist
        
        print(f"  {start_city} ({cities[start_city]}) → {end_city} ({cities[end_city]})"
              f"  = {dist:.2f}")
    
    print(f"Tổng khoảng cách = {total_distance:.2f}")
    return total_distance

# ==== Ví dụ thử ====
cities = np.array([
    [0, 0],   # city 0
    [0, 3],   # city 1
    [4, 0],   # city 2
    [3, 3]    # city 3
])

individual = [0, 1, 3, 2]
calculate_distance(cities, individual)