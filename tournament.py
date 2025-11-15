import random
import numpy as np

class GA_TSP:
    def __init__(self, population):
        self.population = population
    
    def fitness(self, individual):
        """Hàm fitness giả lập (càng ngắn càng tốt, ở đây lấy ngẫu nhiên cho dễ minh họa)"""
        return round(random.uniform(0.2, 1.0), 2) # sinh ra số thực ngẫu nhiên trong khoảng 0.2 - 1.0 và làm tròn 2 chữ số phần thập phân

    def select_parents(self):
        """Tournament Selection: chọn 2 cha mẹ"""
        tournament_size = 3
        selected = []
        
        for parent_id in range(2):  # chọn 2 cha mẹ
            tournament = random.sample(self.population, tournament_size)
            print(f"\n👉 Giải đấu chọn cha mẹ {parent_id+1}:")
            for ind in tournament:
                print(f"   Cá thể {ind} có fitness = {self.fitness(ind)}")
            
            # Chọn cá thể có fitness cao nhất
            winner = max(tournament, key=lambda ind: self.fitness(ind))
            print(f"✅ Người thắng: {winner}")
            selected.append(winner)
        
        return selected


# --- Demo chạy ---
# Quần thể gồm 6 cá thể (mỗi cá thể là 1 lộ trình TSP)
population = [
    [0, 1, 2, 3, 4, 5],
    [3, 2, 5, 1, 4, 0],
    [2, 0, 4, 3, 5, 1],
    [5, 4, 0, 1, 2, 3],
    [1, 3, 0, 2, 4, 5],
    [4, 5, 2, 1, 0, 3]
]

ga = GA_TSP(population)
parents = ga.select_parents()
print("\n🎯 Cha mẹ được chọn:", parents)