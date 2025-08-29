from multiprocessing import Pool
import time

def square(x):
    time.sleep(1)
    return x*x

if __name__ == '__main__':
    nums = [1,2,3,4,5,6,7,8,9]
    with Pool(processes=4) as pool:
        results = pool.map(square, nums)

    print(f'square results:{results}')