
def evaluate_poly(coeffs, x):
    val = 0
    deriv_val = 0
    n = len(coeffs) - 1
    for i, coeff in enumerate(coeffs):
        power = n - i
        val += coeff * (x ** power)
        if power > 0:
            deriv_val += (coeff * power) * (x ** (power - 1))
    return val, deriv_val

def newton_raphson(coeffs, guess, tolerance=1e-7, max_iterations=100):
    x = guess
    for _ in range(max_iterations):
        f_x, df_x = evaluate_poly(coeffs, x)

        if abs(df_x) < 1e-12:
            return None

        next_x = x - f_x / df_x

        if abs(next_x - x) < tolerance:
            return next_x
        x = next_x
    return x

coeff=[1,0,-2,-5]

new_root1 = newton_raphson(coeff, guess=0.5)
new_root2 = newton_raphson(coeff, guess=4.0)

if new_root1 == None or new_root2 == None:
    print("No root found")

print(f"Root of fn are {new_root1},{new_root2}")