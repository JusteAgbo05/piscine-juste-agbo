"Probleme 1 : Résolution et géométrie"

import sympy as sp

print("PROBLEME 1 : Résolution et géométrie")

# Définition de la variable symbolique z
z = sp.symbols('z')
equation = z**3 - (4 - 11*sp.I)*z**2 - (22 + 30*sp.I)*z + 68 + 54*sp.I

# Section A
print("Section A : Résolution d'équation")

# 1. Vérifier que z0 est solution
z0 = 2 + sp.I
verif_z0 = sp.simplify(equation.subs(z, z0)) == 0
print(f"1. z = 2 + i est solution ? {verif_z0}")

# 2. Résolution d'équation
solutions = sp.solve(equation, z)
print(f"2. Les trois solutions brutes de l'équation : {solutions}")

# Identification de zA, zB, zC
solutions_triees = sorted(solutions, key=lambda sol: sp.im(sp.N(sol)), reverse=True)
zA = solutions_triees[0]
zB = solutions_triees[1]
zC = solutions_triees[2]

print(f"3. Identification des affixes ordonnées :")
print(f" zA = {zA} (Partie imaginaire : {sp.im(zA)})")
print(f" zB = {zB} (Partie imaginaire : {sp.im(zB)})")
print(f" zC = {zC} (Partie imaginaire : {sp.im(zC)})")

# Section B : Géometrie
print("\n Section B")

# 4. Calcul de l'affixe de D
zD = zC - zB + zA
print(f"4. Affixe du point D (zD) : {zD}")

# 5. Calcul des distances AB, BC et AC
dist_AB = sp.Abs(zB - zA)
dist_BC = sp.Abs(zC - zB)
dist_AC = sp.Abs(zC - zA)

# Evaluation numérique pour la comparaison
ab_val = float(sp.N(dist_AB))
bc_val = float(sp.N(dist_BC))
ac_val = float(sp.N(dist_AC))

# Vérification de l'hypothese de pythagore
cotes = sorted([ab_val, bc_val, ac_val])
is_rectangle = abs(cotes[2]**2 - (cotes[0]**2 + cotes[1]**2)) < 1e-9

print(f"5. Distances calculées")
print(f" AB = {ab_val:.4f}")
print(f" BC = {bc_val:.4f}")
print(f" AC = {ac_val:.4f}")
print(f"   Le triangle ABC est-il rectangle ? {is_rectangle}")

# 6. Calcul de l'aire
points = [zA, zB, zC, zD]
x = [float(sp.re(sp.N(p))) for p in points]
y = [float(sp.im(sp.N(p))) for p in points]


# formule de Gauss
aire_abcd = 0.5 * abs(sum(x[i]*y[i+1] - x[i+1]*y[i] for i in range(-1, len(points)-1)))
print(f"6. Aire du quadrilatère ABCD : {aire_abcd:.2f}")





