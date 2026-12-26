import numpy as np
import matplotlib.pyplot as plt

# Configuración general de estilo
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})

NAVY = '#1B365D'
TEAL = '#2E86AB'
SLATE = '#6C757D'
ACCENT = '#D9534F'
GREEN = '#2A9D8F'

# 1. Operación Continua (n = 28)
t_cont = [5, 10, 15, 20, 30, 35, 45, 50, 55, 60, 65, 70, 75, 80,
          85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150]
o3_cont = [0.14, 0.14, 0.15, 0.14, 0.14, 0.14, 0.14, 0.13, 0.15, 0.13,
           0.13, 0.13, 0.14, 0.14, 0.14, 0.16, 0.14, 0.17, 0.16, 0.16,
           0.11, 0.14, 0.15, 0.15, 0.13, 0.13, 0.13, 0.13]

media_cont = np.mean(o3_cont)
de_cont = np.std(o3_cont, ddof=1)
cv_cont = (de_cont / media_cont) * 100
print(f"Operación Continua (n={len(o3_cont)}): Media={media_cont:.4f} mg/L, DE={de_cont:.4f}, CV={cv_cont:.2f}%")

fig, ax = plt.subplots(figsize=(7.5, 3.6), dpi=150)
ax.plot(t_cont, o3_cont, marker='o', color=NAVY, linewidth=1.8, markersize=4.5, label='O₃ en botella (mg/L)')
ax.axhline(media_cont, color=TEAL, linestyle='--', linewidth=1.3, label=f'Media ({media_cont:.4f} mg/L, n=28)')
ax.fill_between(t_cont, media_cont - de_cont, media_cont + de_cont, color=TEAL, alpha=0.12, label=f'±1 DE (±{de_cont:.4f} mg/L)')
ax.set_title('Operación Continua: O₃ Residual en Botella vs. Tiempo (n = 28)', fontsize=11, fontweight='bold', color=NAVY)
ax.set_xlabel('Tiempo de operación (min)')
ax.set_ylabel('O₃ residual en botella (mg/L)')
ax.set_ylim(0.09, 0.19)
ax.grid(True, linestyle=':', alpha=0.5)
ax.legend(loc='upper right', fontsize=8)
plt.tight_layout()
plt.savefig('01_operacion_continua.png')
plt.close()

# 2. Paros de Producción: Correlación de Pearson (r) vs O₃ en Botella
vars_paros = ['T. Contacto', 'P. Envío', 'P. Llenado', 'Flujo Aire', 'SDT', 'Turbidez', 'Potencia', 'Residual', 'pH', 'Dosis']
r_pausa = [0.4300, -0.4123, 0.2001, 0.1151, 0.3333, -0.0771, -0.0162, 0.3858, -0.1915, -0.3190]
r_rein = [0.6996, -0.4569, 0.4208, -0.3503, -0.3312, -0.3111, -0.2994, 0.2746, -0.2455, 0.0640]

x = np.arange(len(vars_paros))
width = 0.36
fig, ax = plt.subplots(figsize=(7.8, 3.8), dpi=150)
ax.bar(x - width / 2, r_pausa, width, label='Pausa (n=10)', color=SLATE)
ax.bar(x + width / 2, r_rein, width, label='Reinicio (n=10)', color=TEAL)
ax.axhline(0, color='black', linewidth=0.8)
ax.set_title('Paros de Producción: Correlación de Pearson (r) vs. O₃ en Botella', fontsize=11, fontweight='bold', color=NAVY)
ax.set_ylabel('Coeficiente de Pearson (r)')
ax.set_xticks(x)
ax.set_xticklabels(vars_paros, rotation=28, ha='right')
ax.set_ylim(-0.65, 0.85)
ax.grid(axis='y', linestyle=':', alpha=0.5)
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig('02_paros_pearson.png')
plt.close()

# 3. Pérdida de Ozono por Minuto (5-120 min, n = 24)
t_min = list(range(5, 125, 5))
o3_min = [0.13] * 17 + [0.11, 0.11, 0.10, 0.10, 0.10, 0.10, 0.09]

fig, ax = plt.subplots(figsize=(7.5, 3.6), dpi=150)
ax.plot(t_min, o3_min, marker='o', color=NAVY, linewidth=1.8, markersize=4.5, label='O₃ medido (mg/L)')
ax.axvspan(5, 85, color=GREEN, alpha=0.08, label='Meseta (5–85 min: 0.13 mg/L)')
ax.axvspan(85, 120, color=ACCENT, alpha=0.08, label='Decaimiento activo (85–120 min: k₁=0.0079 min⁻¹)')
ax.set_title('Pérdida de Ozono por Minuto (5–120 min, n = 24)', fontsize=11, fontweight='bold', color=NAVY)
ax.set_xlabel('Tiempo (min)')
ax.set_ylabel('O₃ residual en botella (mg/L)')
ax.set_ylim(0.07, 0.15)
ax.grid(True, linestyle=':', alpha=0.5)
ax.legend(loc='lower left', fontsize=8)
plt.tight_layout()
plt.savefig('03_perdida_minuto.png')
plt.close()

# 4. Pérdida de Ozono por Hora (0-24 h): T1 Base vs T2 Extendida
t_h = list(range(0, 25))
o3_t1 = [0.13] * 12 + [0.12] * 4 + [0.11] * 9
o3_t2 = [0.13] * 8 + [0.12, 0.11, 0.11, 0.10] + [
    0.089375, 0.08125, 0.073125, 0.065, 0.056875,
    0.04875, 0.040625, 0.0325, 0.024375, 0.01625, 0.008125, 0.0, 0.0
]

fig, ax = plt.subplots(figsize=(7.5, 3.6), dpi=150)
ax.plot(t_h, o3_t1, marker='s', color=TEAL, linewidth=1.8, markersize=4, label='T1 Base / Medida (0.13 → 0.11 mg/L; k₁=0.0096 h⁻¹)')
ax.plot(t_h, o3_t2, marker='o', color=ACCENT, linewidth=1.8, markersize=4, label='T2 Extendida (0.13 → 0.00 mg/L; 0–22 h k₁=0.0995 h⁻¹)')
ax.set_title('Pérdida de Ozono por Hora (0–24 h): Serie T1 Base vs. Serie T2 Extendida', fontsize=11, fontweight='bold', color=NAVY)
ax.set_xlabel('Tiempo de almacenamiento (h)')
ax.set_ylabel('O₃ residual en botella (mg/L)')
ax.set_ylim(-0.01, 0.15)
ax.grid(True, linestyle=':', alpha=0.5)
ax.legend(loc='lower left', fontsize=8)
plt.tight_layout()
plt.savefig('04_perdida_hora.png')
plt.close()

print("Gráficas generadas correctamente.")
