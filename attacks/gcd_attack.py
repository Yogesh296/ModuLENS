from math_utils import gcd

def gcd_attack(n1,n2):
    factor = gcd(n1,n2)

    if factor == 1 or factor == n1 or factor == n2:
        return{
            "success" : False,
            "factor" : None,
            "q1" : None,
            "q2" : None
        }

    q1 = n1 // factor
    q2 = n2 // factor

    return{
        "success" : True,
        "factor" : factor,
        "q1" : q1,
        "q2" : q2
    }