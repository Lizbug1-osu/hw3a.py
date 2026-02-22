# =========================================
# HW3a - Normal Distribution Solver
# Output formatted for PyCharm Run Window
# =========================================

import NumericalMethods as NM


def normal_cdf(c, mu, sig):
    return NM.Probability(NM.GPDF, (mu, sig), c, GT=False, N=400)


def solve_for_c(Ptarget, mu, sig):

    def f(c):
        return normal_cdf(c, mu, sig) - Ptarget

    c, iters = NM.Secant(f, mu - 2 * sig, mu + 2 * sig, maxiter=50, xtol=1e-6)
    return c


def main():

    # EXACT PROMPT STYLE LIKE YOUR IMAGE
    mu = float(input("Enter mean μ (default 0):"))
    sig = float(input("Enter standard deviation σ (>0) (default 1):"))

    mode = input("Do you want to solve for c given P or solve for P given c? (type 'c' or 'p'):")

    # ===============================
    # SOLVE FOR c GIVEN P
    # ===============================
    if mode == 'c':

        Ptarget = float(input("Enter probability value (0 < P < 1):"))

        c = solve_for_c(Ptarget, mu, sig)

        print("\nEstimated c for P = %.6f: c = %.6f" % (Ptarget, c))

        # verify probability
        Pcheck = normal_cdf(c, mu, sig)

        print("P(X < %.6f) = %.6f" % (c, Pcheck))

    # ===============================
    # SOLVE FOR P GIVEN c
    # ===============================
    else:

        c = float(input("Enter value of c:"))

        P = normal_cdf(c, mu, sig)

        print("\nEstimated probability:")
        print("P(X < %.6f) = %.6f" % (c, P))


if __name__ == "__main__":
    main()