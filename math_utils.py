def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1

    g, x1, y1 = extended_gcd(b % a, a)

    x = y1 - (b // a) * x1
    y = x1

    return g, x, y


def mod_inverse(e, phi):
    g, x, y = extended_gcd(e, phi)

    if g != 1:
        raise ValueError("Modular inverse does not exist")

    return x % phi



def mod_exp(base, exponent, modulus):
    if exponent<0:
        base = mod_inverse(base,modulus)
        exponent = -exponent
    
    result = 1
    base = base % modulus

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus

        base = (base * base) % modulus
        exponent //= 2

    return result