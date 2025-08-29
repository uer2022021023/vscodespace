from fabric import Connection
ip = '192.168.127.12'
user = 'root'
connect_kwargs = {'password': '666666'}
r = Connection(ip,user,connect_kwargs)

r.run('uname -a')

