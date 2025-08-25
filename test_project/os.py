import os
# This script creates a directory structure and a file if they do not already exist.
if not os.path.exists("/root/test_project"):
    os.makedirs("/root/test_project")
    os.makedirs("/root/test_project_del")

# Clean up the directory if it already exists
if os.path.exists("/root/test_project_del"):
    os.rmdir("/root/test_project_del")    

# Create a file with some content
if not os.path.exists("/root/test_project/test.py"):
    with open("/root/test_project/test.py", "w") as f:
        f.write("print('Hello, World!')\n")
    with open("/root/test_project/first.py", "w") as f:
        f.write("print('This is the first file.')\n")

# Clean up the file if it already exists        
if os.path.exists("/root/test_project/first.py"):
    os.remove("/root/test_project/first.py")

# charge path
path = "/root/test_project"
os.chdir(path)

# Execute a system command and print the result
result = os.system("ls -l")
print("Command executed with exit code:", result)

# get and print an environment variable
path = os.getenv("PATH")
print("Current PATH environment variable:", path)

# set and print a new environment variable
os.environ["MY_VAR"] = "SomeValue"
print("MY_VAR:", os.getenv("MY_VAR"))

# Walk through the directory and print all files 
for root,dirs,files in os.walk("/root/test_project"):
   for file in files:
       print(os.path.join(root,file))

# Clean up created files and directories
import shutil
if os.path.exists("/root/test_project"):
    shutil.rmtree("/root/test_project")

output = os.popen("echo Hello from os.popen").read()
print("Output from os.popen:", output)
