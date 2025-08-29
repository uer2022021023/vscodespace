import concurrent.futures


def task_function():
    return "task_function"


def square(x):
    import time
    time.sleep(x)
    return x * x


"""
executor = concurrent.futures.ThreadPoolExecutor(max_workers=2)
future = executor.submit(task_function)
# reture Future object
# print(future)
# print(future.result())
if future.done():
    print(future.result())
"""
executor1 = concurrent.futures.ProcessPoolExecutor(max_workers=3)
tasks = [executor1.submit(square, i) for i in range(1)]
for future in concurrent.futures.as_completed(tasks):
    print(future.result())
