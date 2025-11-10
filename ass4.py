def mod_exp(base, exp, mod):
    return pow(base, exp, mod)

def demo():
    p = 23
    g = 5

    r = 6
    ra = 15
    pr = 7

    R = mod_exp(g, r, p)
    RA = mod_exp(g, ra, p)
    PR_R = mod_exp(g, pr, p)
    PR_A = mod_exp(g, pr, p)

    print("Choose an option:")
    print("1. Exchange Public Keys between Rohan and Raj")
    print("2. Perform Man-In-The-Middle Attack by Pratham")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        print(f"\nRohan's Public Key: {R}")
        print(f"Raj's Public Key: {RA}")
        S_Rohan = mod_exp(RA, r, p)
        S_Raj = mod_exp(R, ra, p)
        print(f"Rohan computes shared secret: {S_Rohan}")
        print(f"Raj computes shared secret: {S_Raj}")
        if S_Rohan == S_Raj:
            print("Secure communication established.\n")
        else:
            print("Shared secrets do not match!\n")

    elif choice == "2":
        print(f"\nRohan's Public Key: {R}")
        print(f"Raj's Public Key: {RA}")
        print(f"Pratham sends Public Key (to Rohan): {PR_R}")
        print(f"Pratham sends Public Key (to Raj): {PR_A}")
        S_Rohan = mod_exp(PR_R, r, p)
        print(f"Rohan computes shared secret with (what he thinks is Raj): {S_Rohan}")
        S_Raj = mod_exp(PR_A, ra, p)
        print(f"Raj computes shared secret with (what he thinks is Rohan): {S_Raj}")
        S_PrathamRohan = mod_exp(R, pr, p)
        S_PrathamRaj = mod_exp(RA, pr, p)
        print(f"Pratham computes shared secret with Rohan: {S_PrathamRohan}")
        print(f"Pratham computes shared secret with Raj: {S_PrathamRaj}")
        if S_Rohan == S_PrathamRohan and S_Raj == S_PrathamRaj:
            print("\nMan-In-The-Middle attack successful. Pratham can intercept/modify messages.\n")
        else:
            print("\nMITM attack failed!\n")
    else:
        print("\nInvalid option!\n")

if __name__ == "__main__":
    demo()
