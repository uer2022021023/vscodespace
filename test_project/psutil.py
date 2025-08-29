import psutil as psutil

# get cpu info
print('cpu true cores:', psutil.cpu_count(logical=False))
print("CPU Count:", psutil.cpu_count(logical=True))


print("CPU Times:", psutil.cpu_times())
# CPU Times: scputimes(user=9935.1875, system=16427.25, idle=1273716.421875, interrupt=654.109375, dpc=695.78125)

# like top  list of cpu usage for each cpu
for _ in range(10):
    print(psutil.cpu_percent(interval=1, percpu=True))

print("Memory Info:", psutil.virtual_memory())  # 
#Memory Info: svmem(total=17024741376, available=5884153856, percent=65.4, used=11140587520, free=5884153856)
print("Swap Memory Info:", psutil.swap_memory())
#Swap Memory Info: sswap(total=2147479552, used=0, free=2147479552, percent=0.0, sin=0, sout=0)

# disk info 
print("Disk Partitions:", psutil.disk_partitions())
# Disk Partitions: [sdiskpart(device='C:\\', mountpoint='C:\\', fstype='NTFS', opts='rw,fixed'), sdiskpart(device='D:\\', mountpoint='D:\\', fstype='NTFS', opts='rw,fixed')]
print("Disk Usage:", psutil.disk_usage('/'))  # root partition
# Disk Usage: sdiskusage(total=294973861888, used=193993625600, free=100980236288, percent=65.8)
print("Disk IO Counters:", psutil.disk_io_counters())
# Disk IO Counters: sdiskio(read_count=7620942, write_count=2173677, read_bytes=81382259200, write_bytes=40056508928, read_time=3078, write_time=731)

# network info
print("Network IO Counters:", psutil.net_io_counters())
# Network IO Counters: snetio(bytes_sent=590254169, bytes_recv=5800470716, packets_sent=2604151, packets_recv=5026904, errin=0, errout=0, dropin=0, dropout=0)
print('network ifaces:', psutil.net_if_addrs())
"""
{
  'lo0': [snic(family=<AddressFamily.AF_INET: 2>, address='127.0.0.1', netmask='255.0.0.0'), ...],
  'en1': [snic(family=<AddressFamily.AF_INET: 2>, address='10.0.1.80', netmask='255.255.255.0'), ...],
  'en0': [...],
  'en2': [...],
  'bridge0': [...]
}
"""
print("Network Connections:", psutil.net_connections())
"""
[
    sconn(fd=83, family=<AddressFamily.AF_INET6: 30>, type=1, laddr=addr(ip='::127.0.0.1', port=62911), raddr=addr(ip='::127.0.0.1', port=3306), status='ESTABLISHED', pid=3725),
    sconn(fd=84, family=<AddressFamily.AF_INET6: 30>, type=1, laddr=addr(ip='::127.0.0.1', port=62905), raddr=addr(ip='::127.0.0.1', port=3306), status='ESTABLISHED', pid=3725),
    sconn(fd=93, family=<AddressFamily.AF_INET6: 30>, type=1, laddr=addr(ip='::', port=8080), raddr=(), status='LISTEN', pid=3725),
    sconn(fd=103, family=<AddressFamily.AF_INET6: 30>, type=1, laddr=addr(ip='::127.0.0.1', port=62918), raddr=addr(ip='::127.0.0.1', port=3306), status='ESTABLISHED', pid=3725),
    sconn(fd=105, family=<AddressFamily.AF_INET6: 30>, type=1, ..., pid=3725),
    sconn(fd=106, family=<AddressFamily.AF_INET6: 30>, type=1, ..., pid=3725),
    sconn(fd=107, family=<AddressFamily.AF_INET6: 30>, type=1, ..., pid=3725),
    ...
    sconn(fd=27, family=<AddressFamily.AF_INET: 2>, type=2, ..., pid=1)
]
"""

# process info
print("get all Process IDs:", psutil.pids())
# [1234, 5678, 91011, ...]
print("Current Process Info:", psutil.Process())  # default is current process, can pass pid
# Current Process Info: psutil.Process(pid=12345, name='python.exe', status='running', started='2023-10-01 12:34:56')
 
"""
more process info https://liaoxuefeng.com/books/python/third-party-modules/psutil/index.html
p = psutil.Process()

p.name()  # process name
p.exe()   # process executable path
p.cwd()   # current working directory
p.cmdline()  # command line arguments
p.ppid()  # parent process ID   
p.parent()  # parent process info
p.children()  # list of child processes
p.status()  # process status
p.create_time()  # process creation time
...........
"""
# like top command
print('process current:',psutil.tests())
