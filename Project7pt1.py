# lorenz_interactive.py
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

def lorenz(t, state, sigma, rho, beta):
    x, y, z = state
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z
    return [dx, dy, dz]

def simulate(sigma=10.0, rho=28.0, beta=8/3, x0=1.0, y0=1.0, z0=1.0, t_end=40.0):
    t_span = (0, t_end)
    t_eval = np.linspace(0, t_end, 10000)
    sol = solve_ivp(lorenz, t_span, [x0, y0, z0], t_eval=t_eval, args=(sigma, rho, beta), rtol=1e-9, atol=1e-12)
    return sol.t, sol.y

# Initial params
sigma0, rho0, beta0 = 10.0, 28.0, 8/3
x0, y0, z0 = 1.0, 1.0, 1.0
t, Y = simulate(sigma0, rho0, beta0, x0, y0, z0)

# Plot setup
plt.style.use('seaborn-v0_8-darkgrid')
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(1, 2, 1, projection='3d')
ax2 = fig.add_subplot(3, 2, 2)
ax3 = fig.add_subplot(3, 2, 4)
ax4 = fig.add_subplot(3, 2, 6)

line3d, = ax.plot(Y[0], Y[1], Y[2], lw=0.8, color='tab:blue')
ax.set_title('Lorenz attractor')
ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_zlabel('z')

ax2.plot(t, Y[0], color='tab:orange', lw=0.8); ax2.set_title('x(t)')
ax3.plot(t, Y[1], color='tab:green', lw=0.8);  ax3.set_title('y(t)')
ax4.plot(t, Y[2], color='tab:red', lw=0.8);    ax4.set_title('z(t)')

# Sliders
ax_sigma = plt.axes([0.15, 0.02, 0.65, 0.02]); s_sigma = Slider(ax_sigma, 'sigma', 0.1, 30.0, valinit=sigma0)
ax_rho   = plt.axes([0.15, 0.05, 0.65, 0.02]); s_rho   = Slider(ax_rho,   'rho',   0.1, 50.0, valinit=rho0)
ax_beta  = plt.axes([0.15, 0.08, 0.65, 0.02]); s_beta  = Slider(ax_beta,  'beta',  0.1,  6.0, valinit=beta0)

ax_reset = plt.axes([0.83, 0.90, 0.12, 0.05])
btn_reset = Button(ax_reset, 'Reset')

def update(_):
    sigma, rho, beta = s_sigma.val, s_rho.val, s_beta.val
    t, Y = simulate(sigma, rho, beta, x0, y0, z0)
    line3d.set_data(Y[0], Y[1])
    line3d.set_3d_properties(Y[2])

    ax2.clear(); ax2.plot(t, Y[0], color='tab:orange', lw=0.8); ax2.set_title('x(t)')
    ax3.clear(); ax3.plot(t, Y[1], color='tab:green', lw=0.8);  ax3.set_title('y(t)')
    ax4.clear(); ax4.plot(t, Y[2], color='tab:red', lw=0.8);    ax4.set_title('z(t)')
    fig.canvas.draw_idle()

for s in (s_sigma, s_rho, s_beta):
    s.on_changed(update)

def reset(_):
    s_sigma.reset(); s_rho.reset(); s_beta.reset()
btn_reset.on_clicked(reset)

plt.tight_layout()
plt.show()
