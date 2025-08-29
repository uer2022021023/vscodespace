from multiprocessing import Process, Lock


def print_numbers(lock, num):
    with lock:
        for i in range(5):
            print(f"process{num} output :{i}")


if __name__ == '__main__':
    lock = Lock()
    processes = []

    for i in range(5):
        p = Process(target=print_numbers, args=(lock, i))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
