import psutil as psutil

# get cpu info
print('cpu true cores:', psutil.cpu_count(logical=False))
print("CPU Count:", psutil.cpu_count(logical=True))


# CPU Times: scputimes(user=9935.1875, system=16427.25, idle=1273716.421875, interrupt=654.109375, dpc=695.78125)
print("CPU Times:", psutil.cpu_times())

# like top  list of cpu usage for each cpu
for _ in range(10):
    print(psutil.cpu_percent(interval=1, percpu=True))

print("Memory Info:", psutil.virtual_memory())  # in MB

