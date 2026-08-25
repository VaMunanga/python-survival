import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Elapsed: {end - start_time:.4f} seconds")

        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.5)

    return "done"

if __name__== "__main__":
    print(slow_function())




