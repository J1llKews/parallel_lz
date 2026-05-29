import threading
import time
from concurrent.futures import ThreadPoolExecutor

def sum_chunk(chunk):
    """Суммирует кусок списка"""
    return sum(chunk)

def parallel_sum(numbers, num_threads=4):
    #параллельное суммирование через потоки
    if len(numbers) < 100:
        return sum(numbers)
    
    #разбиваем на части
    chunk_size = len(numbers) // num_threads
    chunks = []
    for i in range(0, len(numbers), chunk_size):
        chunks.append(numbers[i:i+chunk_size])
    
    #запускаем потоки
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        results = executor.map(sum_chunk, chunks)
    
    return sum(results)

def run_task1():
    print("\n parallel sum")
    
    #генерим числа
    numbers = list(range(1, 1000001))
    print(f"сгенерировано {len(numbers)} чисел")
    
    #обычное суммирование
    start = time.time()
    normal_sum = sum(numbers)
    normal_time = time.time() - start
    print(f"обычная сумма: {normal_sum} (время: {normal_time:.4f} сек)")
    
    #параллельное суммирование
    start = time.time()
    par_sum = parallel_sum(numbers, 4)
    par_time = time.time() - start
    print(f"параллельная сумма: {par_sum} время: {par_time:.4f} сек")
    
    print(f"ускорение {normal_time/par_time:.2f}x")
    print(f"результаты совпадают: {normal_sum == par_sum}")