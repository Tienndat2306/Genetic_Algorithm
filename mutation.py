import random

class DemoMutate:
    def __init__(self, num_cities=6, mutation_rate=0.05):  
        self.num_cities = num_cities
        self.mutation_rate = mutation_rate

    def mutate(self, individual):
        """Đột biến bằng cách hoán đổi hai thành phố ngẫu nhiên"""
        if random.random() < self.mutation_rate:
            i, j = random.sample(range(self.num_cities), 2)
            print(f"Hai phần tử được chọn là: {i}, {j}")
            individual[i], individual[j] = individual[j], individual[i]
        return individual

# Demo
demo = DemoMutate(num_cities=6, mutation_rate=0.05)
individual = [0, 1, 2, 3, 4, 5]

results = []
for _ in range(5):
    ind_copy = individual.copy()
    mutated = demo.mutate(ind_copy)
    results.append(mutated)
    
print(results)