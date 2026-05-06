Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> name="pavani"
>>> print(name)
pavani
>>> name="pavani"
>>> print("name")
name
>>> city="vja"
>>> print(city)
vja
>>> country="india"
>>> print(country)
india
>>> first name="pavani"
SyntaxError: invalid syntax
>>> first_name="pavani"
>>> print(first_name)
pavani
>>> fname="pavani
SyntaxError: unterminated string literal (detected at line 1)
>>> fname="pavani"
>>> lname="pagolu"
>>> print(fname + lastname)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    print(fname + lastname)
NameError: name 'lastname' is not defined
>>> print(fname+lname)
pavanipagolu
>>> a=3,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=3;b=9
>>> print(a+b)
12
>>> a=2
>>> b=8
>>> print(a+b)
10
>>> a,b=6,8
>>> print(a+b)
14
a=b=c=5
print(a,b,c)
5 5 5
a,b,c=5
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a,b,c=5
TypeError: cannot unpack non-iterable int object
a,b,c=(5,6,7)
print(a,b,c)
5 6 7
a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3, got 8)
a=8
del a
a
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a
NameError: name 'a' is not defined
a
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    a
NameError: name 'a' is not defined
b=10
print(b)
10
if=100
SyntaxError: invalid syntax
a=6
Age=100
print(Age)
100
age=50
print(age)
50
AGE=78
print(AGE)
78
