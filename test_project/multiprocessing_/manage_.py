from multiprocessing import Process, Manager


def worker(share_list, index, value):
    share_list[index] = value


if __name__ == '__main__':
    manager = Manager()
    share_list = manager.list([1, 2, 3, 4, 5])
    processes = []

    for i in range(5):
        p = Process(target=worker, args=(share_list, i, i))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    print(f"share list: {share_list}")
