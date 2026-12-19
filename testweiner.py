from attacks.wiener import wiener_attack,continued_fraction,convergents

e = 7467
n = 11413

result = continued_fraction(e,n)
fractions = convergents(result)

print(result)
print("Convergents:",fractions)
result = wiener_attack(e,n)
print(result)