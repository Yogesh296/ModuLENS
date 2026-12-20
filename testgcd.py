from attacks.gcd_attack import gcd_attack

n1 = 101*107
n2 = 101*113

result = gcd_attack(n1,n2)

print("Modulus 1:", n1)
print("Modulus 2:", n2)
print(result)