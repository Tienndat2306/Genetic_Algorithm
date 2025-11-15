import numpy as np
import random
import time
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import threading

class GeneticAlgorithmTSP:
    def __init__(self, cities, population_size=100, mutation_rate=0.01, generations=100):
        self.cities = cities # danh sách tọa độ các thành phố ví dụ: self.cities[0] = (10, 20).
        self.num_cities = len(cities)
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.generations = generations
        self.population = self.initialize_population()
        self.best_solution = None
        self.best_distance = float('inf')
        self.history = []
        
    def initialize_population(self):
        """Khởi tạo quần thể ban đầu"""
        population = []
        for _ in range(self.population_size):
            individual = list(range(self.num_cities))
            random.shuffle(individual)
            population.append(individual)
        return population
    
    def calculate_distance(self, individual):
        """Tính tổng khoảng cách của một lộ trình"""
        total_distance = 0
        for i in range(self.num_cities):
            start_city = individual[i]
            end_city = individual[(i + 1) % self.num_cities]
            total_distance += np.linalg.norm(self.cities[start_city] - self.cities[end_city])
        return total_distance
    
    def fitness(self, individual):
        """Hàm đánh giá (fitness) - nghịch đảo của khoảng cách"""
        return 1 / self.calculate_distance(individual)
    
    def select_parents(self):
        """Lựa chọn cha mẹ bằng phương pháp tournament selection"""
        tournament_size = 3
        selected = []
        
        for _ in range(2):  # Chọn 2 cha mẹ
            tournament = random.sample(self.population, tournament_size)
            winner = max(tournament, key=lambda ind: self.fitness(ind))
            selected.append(winner)
            
        return selected
    
    def crossover(self, parent1, parent2):
        """Lai ghép sử dụng phương pháp Ordered Crossover (OX)"""
        size = len(parent1)
        child = [-1] * size
        
        # Chọn điểm cắt
        start, end = sorted(random.sample(range(size), 2))
        child[start:end] = parent1[start:end]
        
        # Ghép mảng theo vị trí từ sau điểm cắt quay ngược lại từ đầu (bắt đầu từ end)
        rotated_parent2 = parent2[end:] + parent2[:end]  # Ghép mảng theo vị trí từ sau điểm cắt quay ngược lại từ đầu
        
        # Điền từ rotated_parent2
        pointer = end
        for city in rotated_parent2:  
            if city not in child:
                if pointer >= size:
                    pointer = 0
                child[pointer] = city
                pointer += 1
                
        return child
    
    def mutate(self, individual):
        """Đột biến bằng cách hoán đổi hai thành phố ngẫu nhiên"""
        if random.random() < self.mutation_rate:
            i, j = random.sample(range(self.num_cities), 2) # chọn 2 phần tử ngẫu nhiên khác nhau trong khoảng 0 - num_cities - 1
            individual[i], individual[j] = individual[j], individual[i]
        return individual
    
    def evolve(self):
        """Tiến hóa quần thể qua một thế hệ"""
        new_population = []
        
        # Giữ lại cá thể tốt nhất (elitism)
        new_population.append(self.best_solution if self.best_solution else max(self.population, key=lambda ind: self.fitness(ind)))
        
        # Tạo ra các cá thể mới
        while len(new_population) < self.population_size:
            parent1, parent2 = self.select_parents()
            child = self.crossover(parent1, parent2)
            child = self.mutate(child)
            new_population.append(child)
            
        self.population = new_population
        
        # Cập nhật giải pháp tốt nhất
        current_best = max(self.population, key=lambda ind: self.fitness(ind))
        current_best_distance = self.calculate_distance(current_best)
        
        if current_best_distance < self.best_distance:
            self.best_solution = current_best.copy()
            self.best_distance = current_best_distance
            
        self.history.append(self.best_distance)
        return self.best_solution, self.best_distance
    
    def run(self, progress_callback=None):
        """Chạy thuật toán di truyền"""
        start_time = time.time()
        
        # Khởi tạo best solution
        self.best_solution = max(self.population, key=lambda ind: self.fitness(ind)).copy()
        self.best_distance = self.calculate_distance(self.best_solution)
        self.history.append(self.best_distance)  # Thêm thế hệ 0 vào history
        
        if progress_callback:
            progress_callback(0, self.best_distance, self.best_solution)
        
        for generation in range(1, self.generations + 1):
            best_route, best_distance = self.evolve()
            
            if progress_callback:
                if not progress_callback(generation, best_distance, best_route):
                    break
            
            # In thông tin ra console: tất cả thế hệ nếu ≤ 20, ngược lại mỗi 50 thế hệ
            if self.generations <= 20 or generation % 50 == 0 or generation == self.generations:
                print(f"Generation {generation}: Best Distance = {self.best_distance:.2f}")
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        return self.best_solution, self.best_distance, self.history, execution_time

class TSPGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Giải bài toán TSP bằng Thuật toán Di Truyền")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        self.ga = None
        self.cities = None
        self.is_running = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Input frame
        input_frame = ttk.LabelFrame(main_frame, text="Thông số thuật toán", padding="10")
        input_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Input fields
        ttk.Label(input_frame, text="Số thành phố:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.num_cities_var = tk.StringVar(value="20")
        ttk.Entry(input_frame, textvariable=self.num_cities_var, width=10).grid(row=0, column=1, pady=5, padx=(5, 20))
        
        ttk.Label(input_frame, text="Kích thước quần thể:").grid(row=0, column=2, sticky=tk.W, pady=5)
        self.pop_size_var = tk.StringVar(value="100")
        ttk.Entry(input_frame, textvariable=self.pop_size_var, width=10).grid(row=0, column=3, pady=5, padx=(5, 20))
        
        ttk.Label(input_frame, text="Số thế hệ:").grid(row=0, column=4, sticky=tk.W, pady=5)
        self.generations_var = tk.StringVar(value="100")
        ttk.Entry(input_frame, textvariable=self.generations_var, width=10).grid(row=0, column=5, pady=5, padx=(5, 20))
        
        ttk.Label(input_frame, text="Tỷ lệ đột biến:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.mutation_rate_var = tk.StringVar(value="0.01")
        ttk.Entry(input_frame, textvariable=self.mutation_rate_var, width=10).grid(row=1, column=1, pady=5, padx=(5, 20))
        
        ttk.Label(input_frame, text="Seed:").grid(row=1, column=2, sticky=tk.W, pady=5)
        self.seed_var = tk.StringVar(value="")
        ttk.Entry(input_frame, textvariable=self.seed_var, width=10).grid(row=1, column=3, pady=5, padx=(5, 20))
        
        # Button frame
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=1, column=4, columnspan=2, pady=5)
        
        ttk.Button(button_frame, text="Tạo thành phố", command=self.generate_cities).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Chạy thuật toán", command=self.start_algorithm).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Dừng", command=self.stop_algorithm).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Xuất kết quả", command=self.export_results).pack(side=tk.LEFT, padx=5)
        
        # Progress frame
        progress_frame = ttk.LabelFrame(main_frame, text="Tiến trình", padding="10")
        progress_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        self.progress_var = tk.DoubleVar()
        ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100).grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        self.status_var = tk.StringVar(value="Sẵn sàng")
        ttk.Label(progress_frame, textvariable=self.status_var).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Kết quả", padding="10")
        results_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, width=40, height=10)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Plot frame
        plot_frame = ttk.LabelFrame(main_frame, text="Đồ thị", padding="10")
        plot_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        plot_frame.columnconfigure(0, weight=1)
        plot_frame.rowconfigure(0, weight=1)
        
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, plot_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=2)
        
    def generate_cities(self):
        try:
            num_cities = int(self.num_cities_var.get())
            seed = self.seed_var.get()
            seed = int(seed) if seed else None
            
            if seed:
                random.seed(seed)
                np.random.seed(seed)
            
            self.cities = np.random.rand(num_cities, 2) * 100
            self.status_var.set(f"Đã tạo {num_cities} thành phố")
            self.update_plot()
            
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng nhập số hợp lệ")
    
    def update_plot(self, best_route=None):
        self.fig.clear()
        
        if self.cities is not None:
            ax = self.fig.add_subplot(121)
            ax.scatter(self.cities[:, 0], self.cities[:, 1], c='red', marker='o')
            
            for i, city in enumerate(self.cities):
                ax.annotate(str(i), (city[0], city[1]))
            
            if best_route is not None:
                route = self.cities[best_route]
                route = np.vstack([route, route[0]])
                ax.plot(route[:, 0], route[:, 1], 'b-')
            
            ax.set_title("Lộ trình TSP")
            ax.set_xlim(-5, 105)
            ax.set_ylim(-5, 105)
            
            if hasattr(self, 'ga') and self.ga and self.ga.history:
                ax2 = self.fig.add_subplot(122)
                ax2.plot(self.ga.history)
                ax2.set_title("Biểu đồ hội tụ")
                ax2.set_xlabel("Thế hệ")
                ax2.set_ylabel("Khoảng cách tốt nhất")
                ax2.grid(True)
        
        self.canvas.draw()
    
    def progress_callback(self, generation, best_distance, best_route):
        if not self.is_running:
            return False
        
        progress = (generation / int(self.generations_var.get())) * 100
        self.progress_var.set(progress)
        self.status_var.set(f"Thế hệ {generation}: Khoảng cách tốt nhất = {best_distance:.2f}")
        
        total_generations = int(self.generations_var.get())
        
        # HIỂN THỊ KẾT QUẢ: tất cả nếu ≤ 20, ngược lại hiển thị 10 kết quả đều nhau
        if total_generations <= 20:
            # Hiển thị tất cả các thế hệ
            self.results_text.insert(tk.END, f"Thế hệ {generation}: {best_distance:.2f}\n")
        else:
            # Hiển thị khoảng total_generations//10 kết quả
            if generation % max(1, total_generations // 10) == 0 or generation == total_generations:
                self.results_text.insert(tk.END, f"Thế hệ {generation}: {best_distance:.2f}\n")
        
        self.results_text.see(tk.END)
        
        # CẬP NHẬT ĐỒ THỊ: thường xuyên hơn khi số thế hệ ít
        if total_generations <= 20:
            # Cập nhật mỗi thế hệ nếu ≤ 20
            self.update_plot(best_route)
        else:
            # Cập nhật mỗi 10 thế hệ nếu > 20
            if generation % 10 == 0 or generation == total_generations:
                self.update_plot(best_route)
        
        return True
    
    def start_algorithm(self):
        if self.cities is None:
            messagebox.showwarning("Cảnh báo", "Vui lòng tạo thành phố trước")
            return
        
        if self.is_running:
            return
        
        try:
            population_size = int(self.pop_size_var.get())
            generations = int(self.generations_var.get())
            mutation_rate = float(self.mutation_rate_var.get())
            
            self.ga = GeneticAlgorithmTSP(
                self.cities, population_size, mutation_rate, generations
            )
            
            self.is_running = True
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "Bắt đầu chạy thuật toán...\n")
            
            # Run in separate thread to avoid blocking GUI
            thread = threading.Thread(target=self.run_algorithm)
            thread.daemon = True
            thread.start()
            
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng nhập thông số hợp lệ")
    
    def run_algorithm(self):
        best_route, best_distance, history, exec_time = self.ga.run(self.progress_callback)
        
        self.root.after(0, self.algorithm_finished, best_route, best_distance, exec_time)
    
    def algorithm_finished(self, best_route, best_distance, exec_time):
        self.is_running = False
        self.progress_var.set(100)
        
        self.status_var.set(f"Hoàn thành! Thời gian: {exec_time:.2f}s")
        self.results_text.insert(tk.END, "\nKết quả cuối cùng:\n")
        self.results_text.insert(tk.END, f"Khoảng cách tốt nhất: {best_distance:.2f}km\n")
        self.results_text.insert(tk.END, f"Lộ trình: {best_route}\n")
        self.results_text.insert(tk.END, f"Thời gian thực thi: {exec_time:.2f} giây\n")
        
        self.update_plot(best_route)
        messagebox.showinfo("Hoàn thành", f"Thuật toán hoàn thành!\nKhoảng cách tốt nhất: {best_distance:.2f}km")
    
    def stop_algorithm(self):
        self.is_running = False
        self.status_var.set("Đã dừng")
    
    def export_results(self):
        if not hasattr(self, 'ga') or not self.ga.history:
            messagebox.showwarning("Cảnh báo", "Không có kết quả để xuất")
            return
        
        try:
            with open("tsp_results.txt", "w", encoding="utf-8") as f:
                f.write("KẾT QUẢ GIẢI BÀI TOÁN TSP\n")
                f.write("=========================\n\n")
                f.write(f"Số thành phố: {len(self.cities)}\n")
                f.write(f"Khoảng cách tốt nhất: {self.ga.best_distance:.2f}\n")
                f.write(f"Lộ trình tốt nhất: {self.ga.best_solution}\n\n")
                f.write("Lịch sử khoảng cách:\n")
                for i, dist in enumerate(self.ga.history):
                    f.write(f"Thế hệ {i}: {dist:.2f}\n")
            
            messagebox.showinfo("Thành công", "Đã xuất kết quả ra file tsp_results.txt")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất file: {str(e)}")

def main():
    root = tk.Tk()
    app = TSPGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()