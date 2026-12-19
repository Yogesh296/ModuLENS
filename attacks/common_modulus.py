from math_utils import extended_gcd,gcd,mod_exp

def common_modulus_attack(n,e1,e2,c1,c2):

    g,a,b = extended_gcd(e1,e2)

    if g != 1:
        return{
            "success" : False,
            "message" : "Public exponents are not coprime"
        }

    if gcd(c1,n) != 1 or gcd(c2,n) != 1:
        return{
            "success" : False,
            "message" :  "A ciphertext is not invertible modulo n"
        }

    try:
        part1 = mod_exp(c1,a,n)
        part2 = mod_exp(c2,b,n)

        message = (part1*part2) % n

        return{
            "success" : True,
            "message" : message,
            "a" : a,
            "b" : b
        }

    except ValueError:
        return {
            "success": False,
            "message": "Modular inverse calculation failed"
        }