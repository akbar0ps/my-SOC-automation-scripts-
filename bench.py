import time
import tracemalloc

def measure(func, *args, **kwargs):
    tracemalloc.start()
    start_time = time.perf_counter()
    
    result = func(*args, **kwargs)
    
    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    elapsed_ms = (end_time - start_time) * 1000
    peak_kb = peak / 1024
    
    print(f"[{func.__name__}] Time: {elapsed_ms:.3f} ms | Peak RAM: {peak_kb:.2f} KB")
    return result
