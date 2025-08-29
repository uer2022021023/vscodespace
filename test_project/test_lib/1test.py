from fabric import Connection, SerialGroup

# office doc https://fabfile.org
ip_address = ['10.1.1.1', '10.1.1.2', '10.1.1.3']
r = Connection(host='192.168.164.150', user='root', connect_kwargs={'password': '666666'})
# run cmd
r.run('uname -a')

# file upload
# r.put('nginx.log','/root/nginx.log')

# file download
r.get('/etc/passwd')


# rename r.get('/etc/passwd', 'rename.txt')

def deloy():
    with Connection(host="192.168.164.150", user="root", connect_kwargs={'password': '<PASSWORD>'}) as c:
        c.run('git pull')
        c.run('systemctl enable my_service')


def group_ip():
    group = SerialGroup(*ip_address, user='root', connect_kwargs={'password': '<PASSWORD>'})
    # group.run('ip netns exec my_service')
    for c in group:
        c.run('systemctl start my_service')
