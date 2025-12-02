import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Gateway Analysis
# -------------------------------
lam = 125.0   # arrival rate (pps)
mu  = 500.0   # service rate (pps)
rho = lam / mu

print("=== Gateway Analysis ===")
print(f"Arrival rate λ = {lam} pps")
print(f"Service rate μ = {mu} pps")
print(f"Utilization ρ = {rho:.3f}")

# Finite buffer system: K = buffers + 1 (including service)
buffers = 12
K = buffers + 1

def blocking_prob(rho, K):
    return (1 - rho) * (rho**K) / (1 - rho**(K+1))

p_block = blocking_prob(rho, K)
print(f"Blocking probability with {buffers} buffers: {p_block:.2e}")

# Minimum buffers for < 1e-6 loss
target = 1e-6
for b in range(1, 50):
    K_test = b + 1
    if blocking_prob(rho, K_test) < target:
        print(f"Minimum buffers needed for <1e-6 loss: {b}")
        break

# -------------------------------
# Scaling λ and μ by factor k
# -------------------------------
print("\n=== Scaling λ and μ by factor k ===")

lam0 = lam
mu0  = mu
rho0 = lam0 / mu0

def E_T(lam, mu):
    return 1.0 / (mu - lam)

def E_N(rho):
    return rho / (1.0 - rho)

ks = np.linspace(0.2, 5.0, 200)

rho_vals = (ks*lam0) / (ks*mu0)            # constant == rho0
X_vals   = ks * lam0                       # throughput scales with k
T_vals   = 1.0 / (ks*mu0 - ks*lam0)        # mean time ∝ 1/k
N_vals   = rho_vals / (1.0 - rho_vals)     # constant == E[N0]

fig, axs = plt.subplots(2, 2, figsize=(10, 6))
axs[0,0].plot(ks, rho_vals); axs[0,0].set_title('Utilization ρ (unchanged)')
axs[0,1].plot(ks, X_vals);   axs[0,1].set_title('Throughput X (∝ k)')
axs[1,0].plot(ks, N_vals);   axs[1,0].set_title('Mean number E[N] (unchanged)')
axs[1,1].plot(ks, T_vals);   axs[1,1].set_title('Mean time E[T] (∝ 1/k)')
for ax in axs.flat: ax.set_xlabel('k')
plt.tight_layout(); plt.show()

# -------------------------------
# Quiz Constraint
# -------------------------------
print("\n=== Quiz Constraint ===")

# Service demand = 3 minutes → μ = 1/3 jobs/min
mu_quiz = 1/3

# Derived maximum λ from inequality: λ < 2/9 jobs/min
lam_max = 2/9
print(f"Maximum allowable λ = {lam_max:.3f} jobs/min ≈ {lam_max*60:.2f} jobs/hour")
