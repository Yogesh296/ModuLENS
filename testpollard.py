from attacks.pollard_rho import pollard_rho

n = 8051

factor = pollard_rho(n)

print("Number:",n)
print("Factor:",factor)

if factor:
    print("Other factor:",n//factor)

