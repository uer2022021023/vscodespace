from test_project.paramiko.class_ssh import Linux

class App(object):
    Master_ip = '192.168.164.150'

    Node_ip = ['192.168.164.150','192.168.164.151','192.168.164.152']
    def __init__(self):
        self.host = Linux(self.Master_ip,'root','666666')

    def connect(self):
        self.host.connect()

    def sendcmdroot(self):
        pattern1 = r'.*(密码|password).*'
        pattern2 = r'.*(]#).*'
        cmd1 = 'sudo root'
        cmd2 = '666666' # password
        self.host.execute(cmd1,pattern1)
        self.host.execute(cmd2,pattern2)

    # master file copy to nodes
    def copycmd(self):
        for ip in self.Node_ip:
            print(ip)
            pattern1 = r'.*(]#).*'
            cmd = 'scp root@'+ip+':/home/loog/test.txt /home/loog'
            print(cmd)
            self.host.execute(cmd,pattern1)


if __name__ == '__main__':
    app = App()
    app.connect()
    app.copycmd()
