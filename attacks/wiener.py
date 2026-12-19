from math import isqrt

def continued_fraction(e,n):

    coefficients = []

    while n:
        a = e // n
        coefficients.append(a)

        e,n = n,e%n
        
    return coefficients

def convergents(coefficients):

    result = []

    h_prev2 = 0
    h_prev1 = 1

    k_prev1 = 0
    k_prev2 = 1

    for a in coefficients:
        h = a*h_prev1 + h_prev2
        k = a*k_prev1 + k_prev2

        result.append((h,k))

        h_prev2 = h_prev1
        k_prev2 = k_prev1

        h_prev1 = h
        k_prev1 = k
    
    return result

def verify_candidate(e,n,k,d):
    if k == 0:
        return None
    if (e*d -1) % k != 0:
        return None
    
    phi = (e*d - 1) // k

    s = n - phi + 1

    discriminant = s*s - 4*n

    if discriminant < 0:
        return None
    
    root = isqrt(discriminant)

    if root*root != discriminant:
        return None
    if (s+root) % 2 != 0:
        return None
    
    p = (s-root) // 2
    q = (s+root) // 2

    if p>1 and q>1 and p*q == n:
        return{
            "success" : True,
            "d" : d,
            "p" : p,
            "q" : q
        }
    
    return None

def wiener_attack(e,n):

    coefficients = continued_fraction(e,n)
    fractions = convergents(coefficients)

    for k,d in fractions:

        result = verify_candidate(e,n,k,d)

        if result is not None:
            return result

    return {
        "success" : False,
        "d" : None,
        "p" : None,
        "q" : None
    }