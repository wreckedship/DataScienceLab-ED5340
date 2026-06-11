

def derivative(f, x, h=1e-6):
    f_prime = (f(x + h) - f(x)) / h
    return f_prime

def f1(x):
    return x**3 - 4*x**2 + 6

p = 2.0

an_f_prime = 3*p**2 - 8*p


approx_derivative = derivative(f1, p)

print(f"Approximate first derivative: {approx_derivative}")
print(f"Analytical (true) value: {an_f_prime}") 
