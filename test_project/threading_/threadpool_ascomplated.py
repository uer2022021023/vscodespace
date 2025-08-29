import concurrent.futures
import time

def square(x):
    time.sleep(x)
    return x * x

if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor(max_workers=3) as executor:
        tasks = [executor.submit(square, i) for i in range(10)]
        for future in concurrent.futures.as_completed(tasks):
            try:
                print(future.result())
            except Exception as exc:
                print(f"Task generated an exception: {exc}")

"""
# lock

shared_data = 0
lock = threading.Lock()


def increment_shared_data():
    global shared_data
    with lock:
        shared_data += 1
"""