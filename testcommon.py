from attacks.common_modulus import common_modulus_attack
from math_utils import mod_exp

n = 55
e1 = 3
e2 = 7
c1 = 5
c2 = 18
m = 2


result = common_modulus_attack(n,e1,e2,c1,c2)

print("Cipertext 1:",c1)
print("Cipertext 2:",c2)
print(result)