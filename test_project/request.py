import  requests

r = requests.get("baibu.com",)
print('status',r.status_code)

print('text',r.text)
print('headers',r.headers)
