
def integer_nth_root(x, n):
    if x < 0 or n <= 0:
        raise ValueError("Invalid input")

    if x == 0:
        return 0

    low = 0
    high = 1 << ((x.bit_length() + n - 1) // n)

    while low <= high:
        mid = (low + high) // 2
        value = mid ** n

        if value == x:
            return mid

        if value < x:
            low = mid + 1
        else:
            high = mid - 1

    return high


def low_public_exponent_attack(c, e, n):
    if n <= 1 or e <= 1 or c < 0:
        return {
            "success": False,
            "message": "Invalid RSA parameters"
        }

    if c >= n:
        return {
            "success": False,
            "message": "Ciphertext must be smaller than modulus"
        }

    m = integer_nth_root(c, e)

    if m ** e == c:
        return {
            "success": True,
            "message": m
        }

    return {
        "success": False,
        "message": "Exact integer root not found"
    }
