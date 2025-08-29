import concurrent.futures
import threading

import requests


class DownloadThread:
    def __init__(self, urls, num_threads):
        self.urls = urls
        self.num_threads = num_threads
        self.results = []
        self.lock = threading.Lock()

    def download(self, url):
        try:
            response = requests.get(url, stream=True)
            file_name = url.split('/')[-1]
            with self.lock:
                with open(file_name, 'wb') as f:
                    f.write(response.content)
                self.results.append(file_name)
            print(f'Downloaded {file_name}')

        except Exception as e:
            print(f'failed to download {url}: {e}')

    def start_download(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.num_threads) as executor:
            executor.map(self.download, self.urls)


if __name__ == '__main__':
    urls = ['https://www.baidu.com', 'https://www.baidu.com', 'https://www.baidu.com']
    download_thread = DownloadThread(urls, 4)
    download_thread.start_download()
