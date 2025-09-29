import unittest
from functions.run_python_file import run_python_file

print('TESTS ------------------------------------------')

result = run_python_file("calculator", "main.py") 
print('RESULT 1 -----------------------------------------')
print(result)

result = run_python_file("calculator", "main.py", ["3 + 5"])
print('RESULT 2 -----------------------------------------')
print(result)

result = run_python_file("calculator", "tests.py")
print('RESULT 3 -----------------------------------------')
print(result)

result = run_python_file("calculator", "../main.py") 
print('RESULT 4 -----------------------------------------')
print(result)

result = run_python_file("calculator", "nonexistent.py")
print('RESULT 5 -----------------------------------------')
print(result)