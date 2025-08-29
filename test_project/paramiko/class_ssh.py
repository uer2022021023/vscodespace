import re
from time import sleep

import paramiko


class Linux(object):
    def __init__(self, ip, username, password, timeout=10):
        self.ip = ip
        self.username = username
        self.password = password
        self.timeout = timeout

        self.t = ''
        self.chan = ''
        self.try_times = 3

    def connect(self):
        while True:
            try:
                self.t = paramiko.Transport(sock=(self.ip, 22))
                self.t.connect(username=self.username, password=self.password)
                self.chan = self.t.open_session()
                self.chan.settimeout(self.timeout)
                self.chan.get_pty()
                self.chan.invoke_shell()
                print(u'Connected to %s' % self.ip)
                print(self.chan.recv(65535).decode('utf-8'))
                return
            except Exception:
                if self.try_times != 0:
                    print(u'connect %s failed, retry' % self.ip)
                    self.try_times = self.try_times - 1
                else:
                    print(u'reconnect %s failed   end the program' % self.try_times)
                    exit(1)

    def disconnect(self):
        self.chan.close()
        self.t.close()

    def execute(self, cmd, pattern=r'.*'):
        cmd += '\r'
        patt = pattern
        p = re.compile(patt)
        result = ''
        self.chan.send(cmd)
        while True:
            sleep(0.5)
            ret = self.chan.recv(65535).decode('utf-8')
            result += ret
            if p.search(ret):
                print(result)
                return result


if __name__ == '__main__':
    host = Linux('192.168.164.150', 'root', '666666')
    host.connect()
    host.execute('yum makecache', r'.*元数据.*')

    host.disconnect()
