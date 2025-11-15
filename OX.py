import random

def crossover_ox_circular(parent1, parent2, start=None, end=None):
    """Lai ghép OX - duyệt parent2 từ sau đoạn cắt xoay vòng"""
    size = len(parent1)
    child = [-1] * size # Đánh dấu cho tất cả phần tử của child = -1
    
    # Chọn điểm cắt ngẫu nhiên nếu không chỉ định
    if start is None or end is None:
        start, end = sorted(random.sample(range(size), 2))
    
    # Sao chép đoạn giữa từ parent1
    child[start:end] = parent1[start:end]
    
    # Tạo parent2 xoay vòng: bắt đầu từ end
    rotated_parent2 = parent2[end:] + parent2[:end]
    
    # Điền các thành phố còn lại từ rotated_parent2
    pointer = end
    for city in rotated_parent2:
        if city not in child:
            if pointer >= size:
                pointer = 0
            child[pointer] = city
            pointer += 1
                
    return child, start, end, rotated_parent2

# Ví dụ test
if __name__ == "__main__":
    p1 = [0,1,2,3,4,5,6,7,8,9]
    p2 = [4,5,2,1,8,0,7,6,9,3]
    
    child, s, e, rotated_p2 = crossover_ox_circular(p1, p2, 2, 7)
    
    print("Parent1:      ", p1)
    print("Parent2:      ", p2)
    print(f"Điểm cắt:     {s}..{e}")
    print("Parent2 xoay: ", rotated_p2)
    print("Child:        ", child)