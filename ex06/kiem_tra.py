import time
import giao_dich_lon
from giao_dich_lon import largest

assert largest([150000, 2500000, 49000, 1000000, 320000]) == 2500000
assert largest([75000]) == 75000
print("pass muc 1")

assert largest([]) is None
print("pass muc 2")

assert largest([100000, 500000, 200000, 500000]) == 500000
ds = [10, 20, 30]
_ = largest(ds)
assert ds == [10, 20, 30]
print("pass muc 3")

t0 = time.time()
growing = [10000 * k for k in range(1, 31)]
assert largest(growing) == 300000
assert time.time() - t0 < 1.0
print("pass muc 4")

with open(giao_dich_lon.__file__, "r", encoding="utf-8") as f:
    code = f.read()
phan_ham = code.split("june =")[0]
assert "max(" not in phan_ham
assert "for " not in phan_ham
assert "while " not in phan_ham
print("pass muc 5 - xong het")