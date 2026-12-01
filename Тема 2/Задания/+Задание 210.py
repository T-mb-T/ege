# Решение
from itertools import product
print("x y z w")
for x, y, z, w in product(range(2), repeat=4):
    if ((x <= y) or (y == w)) and ((x or z) == w):
        print(x, y, z, w)





answer = "zyxw"

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(2, 210, answer, '9143f4e8bb70c861dcdb22bb9374e909'))