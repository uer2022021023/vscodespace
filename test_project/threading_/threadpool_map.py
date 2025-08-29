import concurrent.futures

def square(num):
    return num * num


if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        result = executor.map(square, range(10))
        # reture Iterator object
        for num in result:
            print(num)
        print(result)
