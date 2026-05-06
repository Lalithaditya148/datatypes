Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype conversions
>>> #int
>>> int(6)
6
>>> int(6.7)
6
>>> int(6+8j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(6+8j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int("hello")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
>>> int(True)
1
>>> int(False)
0
>>> #float
>>> float(1)
1.0
>>> float(2.5)
2.5
>>> float("hello")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
>>> float(8+9j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(8+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #str
str(1)
'1'
str(2.8)
'2.8'
str(8+8j)
'(8+8j)'
str("hello")
'hello'
str(True)
'True'
str(False)
'False'
#bool
bool(1)
True
bool(1.4)
True
bool("hello")
True
bool(9+8j)
True
bool(True)
True
bool(False)
False
#complex
complex(1)
(1+0j)
complex(2.8)
(2.8+0j)
complex("hello")
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    complex("hello")
ValueError: complex() arg is a malformed string
complex(True)
(1+0j)
complex(False)
0j
