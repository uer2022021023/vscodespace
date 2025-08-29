import threading

lock = threading.Lock()
counter = 0

def lock_test():
    global counter
    for _ in range(100):
        with lock:
            counter += 1



if __name__ == '__main__':
    threads = [ threading.Thread(target=lock_test) for _ in range(5) ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print('All threads done')
    print(counter)