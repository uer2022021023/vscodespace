import paramiko


def remote_connection():
    ip = "192.168.164.150"
    port = 22
    username = "root"
    password = "666666"

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(ip, port, username, password)
    print('successfully connected')

    ls = 'ls'
    stdin, stdout, stderr = ssh.exec_command(ls)
    result = stdout.readlines()
    print(result)
    ssh.close()


remote_connection()
