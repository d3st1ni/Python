# Lesson 2 - Task 2.8
# Rounding lab: for x = 2.675, 2.5, 3.5 and -7 / 2 print round(x), round(x, 2),
# int(x), math.floor(x) and math.ceil(x) in one row per number.
# Look at round(2.675, 2): it is not what a calculator says (2.67, because of how floats are stored).

import math

x = 2.675
print(f"x={x:6}  round={round(x)}  round2={round(x, 2)}  int={int(x)}  floor={math.floor(x)}  ceil={math.ceil(x)}")
x = 2.5
print(f"x={x:6}  round={round(x)}  round2={round(x, 2)}  int={int(x)}  floor={math.floor(x)}  ceil={math.ceil(x)}")
x = 3.5
print(f"x={x:6}  round={round(x)}  round2={round(x, 2)}  int={int(x)}  floor={math.floor(x)}  ceil={math.ceil(x)}")
x = -7 / 2
print(f"x={x:6}  round={round(x)}  round2={round(x, 2)}  int={int(x)}  floor={math.floor(x)}  ceil={math.ceil(x)}")
