Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #int
>>> int(7)
7
>>> int(7.7)
7
>>> int("chandana")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("chandana")
ValueError: invalid literal for int() with base 10: 'chandana'
>>> int(7+1j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(7+1j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
\
>>> int(False)
0
>>> #float
>>> float(7)
7.0
>>> float(7.1)
7.1
>>> float("chandana")
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    float("chandana")
ValueError: could not convert string to float: 'chandana'
>>> float(7+1j)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float(7+1j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #complex
>>> complex(7)
(7+0j)
>>> complex(7.87)
(7.87+0j)
>>> complex(7+8j)
(7+8j)
>>> complex("chandana")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    complex("chandana")
ValueError: complex() arg is a malformed string
complex(True)
(1+0j)
complex(False)
0j
#string
str(7)
'7'
str(7.7)
'7.7'
str(chandana)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    str(chandana)
NameError: name 'chandana' is not defined
str("chandana")
'chandana'
str(1=2j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
str(1+2j)
'(1+2j)'
str(True)
'True'
str(False)
'False'
#boolean
bool(7)
True
bool(7.7)
True
bool(7+1j)
True
bool("chandana")
True
bool(True)
True
bool(False)
False
