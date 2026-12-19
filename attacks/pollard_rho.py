from math_utils import gcd

def pollard_rho(n):
    if n % 2 == 0:
        return 2

    x = 2
    y = 2
    c = 1 
    d = 1
     
    while d == 1:
        x = (x*x+c) % n
        y = (y*y+c) % n
        y = (y*y+c) % n

        d = gcd(abs(x-y),n)

    if d == n:
        return None

    return d