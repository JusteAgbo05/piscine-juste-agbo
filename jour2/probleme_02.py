from scipy.stats import hypergeom

X = hypergeom(200, 120, 3)
Y = hypergeom(200, 30, 3)

print("Probleme 2")
print("1.", f"{X.pmf(3):.4f}")
print("2.", f"{Y.pmf(1):.4f}")
print("3. E = ", f"{X.mean():.1f}" , ";", "V =", f"{X.var():.4f}")
print("4.", f"{X.sf(1):.4f}")