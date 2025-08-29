import sys

# Display the command-line arguments like $0 
print('argv0:', sys.argv[0]) # current script name
for i in range(len(sys.argv)):
    print(f'argv[{i}] = {sys.argv[i]}')

# Redirecting output to a file
original_stdout = sys.stdout
with open('output.txt', 'w') as f:
    sys.stdout = f  # Change the standard output to the file we created.
    print('This will be written to the file.')
    print('Another line in the file.')
sys.stdout = original_stdout  # Reset the standard output to its original value 
print("This will be printed to the console.")

print('python version:', sys.version)
print('operation system', sys.platform)

if len(sys.argv) != 4:
    print("用法: python calculator.py <操作数1> <运算符> <操作数2>")
    sys.exit(1)

try:
    num1 = float(sys.argv[1])
    operator = sys.argv[2]
    num2 = float(sys.argv[3])

    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("错误: 除数不能为零。")
            sys.exit(1)
        result = num1 / num2
    else:
        print("错误: 不支持的运算符。")
        sys.exit(1)

    print(f"结果: {result}")
except ValueError:
    print("错误: 操作数必须是有效的数字。")
    sys.exit(1)


