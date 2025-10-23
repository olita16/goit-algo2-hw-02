from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)
    
    jobs.sort(key=lambda x: (x.priority, -x.volume))
    
    print_order = []
    total_time = 0
    i = 0
    n = len(jobs)
    
    while i < n:
        current_volume = 0
        current_items = 0
        batch_time = 0
        batch_ids = []
        
        for j in range(i, n):
            if (current_volume + jobs[j].volume <= printer.max_volume) and (current_items + 1 <= printer.max_items):
                batch_ids.append(jobs[j].id)
                current_volume += jobs[j].volume
                current_items += 1
                batch_time = max(batch_time, jobs[j].print_time)
        
        print_order.extend(batch_ids)
        total_time += batch_time
        
        jobs = [job for job in jobs if job.id not in batch_ids]
        n = len(jobs)
    
    return {
        "print_order": print_order,
        "total_time": total_time
    }

def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    for idx, jobs in enumerate([test1_jobs, test2_jobs, test3_jobs], 1):
        result = optimize_printing(jobs, constraints)
        print(f"\nТест {idx}:")
        print(f"Порядок друку: {result['print_order']}")
        print(f"Загальний час: {result['total_time']} хвилин")

if __name__ == "__main__":
    test_printing_optimization()
