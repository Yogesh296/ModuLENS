from math import isqrt

def fermat_factor(n, max_iterations = 100000):

    a = isqrt(n)

    if a*a < n :
        a += 1
    
    for i in range(max_iterations):

        b_sq = a*a - n

        b = isqrt(b_sq)

        if b*b == b_sq:
            p = a-b
            q = a+b

            if p*q == n:
                return {
                    "success" : True,
                    "p" : p,
                    "q" : q,
                    "iterations" : i + 1
                }

        a += 1

    return{
        "success" : False,
        "p" : None,
        "q" : None,
        "iterations" : max_iterations
    }