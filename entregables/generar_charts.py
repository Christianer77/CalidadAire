"""Genera los gráficos de la ayuda memoria (Centro de Especialidades Otavalo, ene-sep/oct 2026).

Todas las cifras provienen de los dos informes de Otavalo; no se inventa ningún dato.
"""
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

OUT = os.environ["CHART_DIR"]
for f in ("GOTHIC.TTF", "GOTHICB.TTF"):
    fm.fontManager.addfont(os.path.join(r"C:\Windows\Fonts", f))
plt.rcParams.update({
    "font.family": "Century Gothic", "font.size": 6.5, "axes.spines.top": False,
    "axes.spines.right": False, "axes.edgecolor": "#8A8FA8", "axes.linewidth": 0.6,
    "xtick.color": "#0B2159", "ytick.color": "#0B2159", "axes.labelcolor": "#0B2159",
})
BLUE, GOLD, NAVY, RED, GREY = "#1523A0", "#FFD937", "#0B2159", "#C62828", "#B8BDD6"
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep"]
W, H = 8.7 / 2.54, 5.4 / 2.54


def es(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def save(fig, name):
    fig.tight_layout(pad=0.4)
    fig.savefig(os.path.join(OUT, name), dpi=300)
    plt.close(fig)


# 1. NA-52 dispositivos médicos: resultado vs meta
res = [87.60, 86.40, 86.35, 84.74, 76.64, 77.18, 75.83, 72.38, 72.92]
meta = [70, 70, 70, 75, 75, 75, 75, 75, 75]
fig, ax = plt.subplots(figsize=(W, H))
x = list(range(9))
ax.bar(x, res, color=BLUE, width=0.62, zorder=2)
ax.bar([9.3], [80.0], color="white", edgecolor=BLUE, hatch="////", width=0.62, linewidth=0.8, zorder=2)
ax.step([-0.5] + [i + 0.5 for i in x] + [9.8], [70] + meta + [75], where="post", color="#E0A800", lw=1.6, zorder=3)
for i, v in enumerate(res):
    ax.text(i, v - 7, es(v), ha="center", fontsize=5.4, color="white", fontweight="bold", zorder=5)
ax.text(9.3, 81.2, "80,0*", ha="center", fontsize=5.4, color=NAVY)
ax.set_xticks(x + [9.3]); ax.set_xticklabels(MESES + ["Oct*"])
ax.set_ylim(0, 118); ax.set_yticks([0, 20, 40, 60, 80, 100]); ax.set_ylabel("%"); ax.yaxis.grid(True, color="#E3E5F0", lw=0.5, zorder=0)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Line2D([0], [0], color="#E0A800", lw=1.6)],
          labels=["Resultado", "Meta (70 % ene–mar; 75 % desde abril)"], loc="upper left", fontsize=5.4, frameon=False,
          ncol=1, bbox_to_anchor=(0.0, 1.02))
save(fig, "c1_na52.png")

# 2. Medicamentos
med = [74, 72, 72, 64, 54, 62, 67, 66, 65]
fig, ax = plt.subplots(figsize=(W, H))
ax.plot(x, med, color=BLUE, marker="o", ms=3.2, lw=1.5, zorder=3)
ax.plot([8, 9.3], [65, 71], color=BLUE, lw=1, ls=":", zorder=2)
ax.plot([9.3], [71], marker="o", ms=4, mfc="white", mec=BLUE, mew=1.2, zorder=4)
for i, v in enumerate(med):
    ax.text(i, v + (2.0 if i != 4 else -4.6), f"{v} %", ha="center", fontsize=5.4, color=NAVY)
ax.text(9.3, 73.2, "71 %*", ha="center", fontsize=5.4, color=NAVY)
ax.set_xticks(x + [9.3]); ax.set_xticklabels(MESES + ["Oct*"])
ax.set_ylim(45, 82); ax.set_ylabel("%"); ax.yaxis.grid(True, color="#E3E5F0", lw=0.5, zorder=0)
save(fig, "c2_medicamentos.png")

# 3. Citas agendadas vs efectivas y ausentismo
ag = [8908, 7846, 9087, 8460, 8049, 9278, 8452, 8465, 9826]
ef = [7096, 6402, 7529, 6849, 6727, 7453, 6851, 7079, 8229]
aus = [20.34, 18.40, 17.15, 19.04, 16.42, 19.67, 18.94, 16.37, 16.25]
fig, ax = plt.subplots(figsize=(W, H))
bw = 0.38
ax.bar([i - bw / 2 for i in x], ag, bw, color=GREY, label="Citas agendadas", zorder=2)
ax.bar([i + bw / 2 for i in x], ef, bw, color=BLUE, label="Citas atendidas", zorder=2)
ax.set_ylim(0, 16500); ax.set_ylabel("Citas")
ax.set_yticks([0, 4000, 8000, 12000]); ax.set_yticklabels(["0", "4.000", "8.000", "12.000"])
ax.set_xticks(x); ax.set_xticklabels(MESES)
ax2 = ax.twinx(); ax2.spines["right"].set_visible(True); ax2.spines["right"].set_color("#8A8FA8")
ax2.plot(x, aus, color="#C62828", marker="o", ms=2.8, lw=1.3, label="Ausentismo (%)", zorder=4)
for i, v in enumerate(aus):
    ax2.text(i, v + 0.9, es(v), ha="center", fontsize=5.0, color="#C62828")
ax2.set_ylim(0, 24); ax2.set_ylabel("Ausentismo (%)", color="#C62828"); ax2.tick_params(axis="y", colors="#C62828")
ax2.spines["top"].set_visible(False)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=5.2, frameon=False, ncol=3, bbox_to_anchor=(-0.02, 1.04), columnspacing=0.8, handlelength=1.2)
save(fig, "c3_citas_ausentismo.png")

# 4. Espera por especialidad
esp = [("Traumatología y ortopedia", 83.68), ("Medicina interna", 57.34), ("Cardiología", 38.86), ("Ginecología", 31.69),
       ("Psicología", 20.45), ("Dermatología", 12.62), ("Endocrinología", 12.40), ("Medicina familiar", 9.48),
       ("Medicina general", 8.87), ("Estomatología/Odontología", 8.63), ("Pediatría", 6.69)]
fig, ax = plt.subplots(figsize=(W, H))
names = [e[0] for e in esp][::-1]; vals = [e[1] for e in esp][::-1]
cols = [BLUE if v > 17.84 else GREY for v in vals]
ax.barh(names, vals, color=cols, height=0.64, zorder=2)
for i, v in enumerate(vals):
    ax.text(v + 1, i, es(v, 2), va="center", fontsize=5.4, color=NAVY, zorder=5, bbox=dict(fc="white", ec="none", pad=0.6))
ax.axvline(17.84, color="#E0A800", lw=1.4, ls="--", zorder=3)
ax.text(19.0, 0.2, "Total general: 17,84 días", fontsize=5.4, color="#8A6A00", va="center")
ax.set_xlim(0, 97); ax.set_xlabel("Días promedio de espera"); ax.tick_params(axis="y", labelsize=5.6)
ax.xaxis.grid(True, color="#E3E5F0", lw=0.5, zorder=0)
save(fig, "c4_espera.png")
print("charts ok")
