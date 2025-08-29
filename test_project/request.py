import  requests

r = requests.get("https://learnwithme.top",)
print('status',r.status_code)

print('text',r.text)
print('content',r.content)
print('headers',r.headers)

# serach?a=1
r = requests.get("https://learnwithme.top",params={'a':1})
headers = {'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
r = requests.get("https://learnwithme.top",params={'a':1},headers=headers)

File = {'file': open('test.dat','rb')}
r = requests.post("https://learnwithme.top",files=File)