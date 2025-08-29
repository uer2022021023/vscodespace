from multiprocessing import Process
from time import sleep


def worker(i):
    print(f'worker{i} is running')
    sleep(1)
    print(f'worker{i} is done')

if __name__ == '__main__':
    processes = []
    for i in range(10):
        p = Process(target=worker, args=(i,))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    print('all done')

