from typing import List, Tuple

def find_min_max(arr: List[int]) -> Tuple[int, int]:
    n = len(arr)
    
    if n == 1:
        return arr[0], arr[0]
    elif n == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    mid = n // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)
    
    return overall_min, overall_max

arr = [5, 3, 8, 2, 7, 4, 6, 1, 9, 0]
min_val, max_val = find_min_max(arr)
print(f"Мінімум: {min_val}, Максимум: {max_val}")
