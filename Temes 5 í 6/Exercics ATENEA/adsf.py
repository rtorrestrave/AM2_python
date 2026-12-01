import numpy as np
import matplotlib.pyplot as plt

# Codi inicial de lectura del fitxer
file = open("funcio.txt", "r")
f = []
for s in file:
    f.append(float(s))
file.close()

# --- CONTINUACIÓ DEL CODI ---

# 1. Extraiem els extrems de l'interval [a, b] i els valors de la funció
a = f[-2]
b = f[-1]
y = np.array(f[:-2])

# 2. Calculem el nombre de passos N, el pas h i la malla de punts x
N = len(y) - 1          # Si hi ha N+1 punts, hi ha N passos
h = (b - a) / N
x = np.linspace(a, b, N + 1)

# 3. Aproximació de la derivada per diferències centrades als punts interiors
# Fórmula: f'(x_i) ≈ (y_{i+1} - y_{i-1}) / (2h)  per a i = 1, ..., N-1
x_int = x[1:-1]
df = (y[2:] - y[:-2]) / (2 * h)

# 4. Càlcul de la derivada al punt mig (a + b) / 2
# Com que N és parell, el punt mig correspon exactament al node d'índex N // 2
idx_mig = N // 2
df_mig = (y[idx_mig + 1] - y[idx_mig - 1]) / (2 * h)   # Equivalent a df[idx_mig - 1]
print(f"La derivada aproximada en x = {(a + b) / 2} és: {df_mig}")

# 5. Representació gràfica de l'aproximació de f'(x)
plt.figure(figsize=(8, 5))
plt.plot(x_int, df, "o-", label="Aproximació $f'(x)$ (dif. centrades)")
plt.plot((a + b) / 2, df_mig, "ro", label=f"Punt mig x = {(a + b) / 2}")
plt.xlabel("x")
plt.ylabel("f'(x)")
plt.title("Derivada aproximada per diferències centrades")
plt.grid(True)
plt.legend()
plt.show()