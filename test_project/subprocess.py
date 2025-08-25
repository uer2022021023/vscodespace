import subprocess
# Example of using subprocess to run a shell command (capture_output strreams stdout and stderr)
Ret = subprocess.run('ls -l', shell=True, capture_output=True, text=True)
# when args is a 'ls -l' need shell=True
# when args is a list like ['ls', '-l'] need shell=False  (shell defaults to False) 
print(Ret)

print("Return code:", Ret.returncode)

print("Standard Output:", Ret.stdout)

# stdout real-time output subprocess.pipe receive  output  (capture_output only in run())
process = subprocess.Popen('ping -c 4 www.example.com', shell=True, stdout=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
for line in process.stdout:
    print(line.strip())

#exmple of checking service status
result = subprocess.run(['systemctl','is_active', 'nginx'])
print("Nginx service is:", result.stdout.strip())