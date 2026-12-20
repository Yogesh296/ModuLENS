from attacks.low_public_exponent import low_public_exponent_attack

m = 42
e = 3
n = 101 * 113

c = m ** e

result = low_public_exponent_attack(c, e, n)

print("Plaintext:", m)
print("Public exponent:", e)
print("Modulus:", n)
print("Ciphertext:", c)
print(result)
