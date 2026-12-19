from attacks.fermat import fermat_factor

def analyze_rsa(n):

    print("\nStarting RSA Analysis...")

    print("\nChecking for factors using Fermat factorization...")

    result = fermat_factor(n)

    if result["success"]:

        print("\nVulnerability detected!")

        print("Attack: Fermat Factorization")
        print("Factor p:",result["p"])
        print("Factor q:",result["q"])
        print("Iteration:",result["iterations"])

    else:

        print("\nFermat factorization unsuccessful")
        
    return result

if __name__ == "__main__":

    n = 101 * 107

    analyze_rsa(n)