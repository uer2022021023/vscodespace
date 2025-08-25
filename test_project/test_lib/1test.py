import psutil
# get cpu info
print("Network IO Counters:", psutil.net_io_counters())

print('network ifaces:', psutil.net_if_addrs())

