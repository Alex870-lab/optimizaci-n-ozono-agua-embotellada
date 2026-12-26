# Optimización y Cinética del Ozono Residual (O₃) en Agua Embotellada

Estudio experimental cuantitativo, modelado cinético y auditoría estadística de las variables de proceso (**variables X**) que determinan la concentración de ozono residual en botella (**variable Y**) en una planta embotelladora de bebidas en Culiacán, Sinaloa (periodo enero–junio de 2025).

> **Nota de confidencialidad:** Este repositorio contiene únicamente metodología, hallazgos estadísticos auditados y visualizaciones anonimizadas. Se han retirado nombres comerciales, logotipos, códigos internos de documentación y datos sensibles de planta.

---

## 🎯 Objetivo

Evaluar el comportamiento y la estabilidad del ozono residual (O₃) en agua purificada embotellada durante operación continua, paros de producción y almacenamiento posterior al llenado. El estudio opera dentro del marco de las **Buenas Prácticas de Manufactura (BPM)** y apoya los controles preventivos alineados con **HACCP**, **ISO 22000** y la **NOM-201-SSA1-2015**.

---

## 📊 Resumen de Hallazgos (Datos Auditados)

| Escenario | n | Media O₃ (mg/L) | DE (mg/L) | CV (%) | Hallazgo Principal |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Operación Continua** | 28 | 0.1407 | 0.0125 | 8.85% | Mayor correlación con residual en torre (`r = +0.6308`), potencia (`r = +0.5051`) y flujo de aire (`r = +0.4972`). Sin decaimiento neto frente al tiempo. |
| **Paros · Pausa** | 10 | 0.1170 | 0.0142 | 12.12% | Mayor `r`: tiempo de contacto (`+0.4300`) y presión de envío (`-0.4123`). |
| **Paros · Reinicio** | 10 | 0.1220 | 0.0123 | 10.08% | Recuperación de **+4.3%** vs. Pausa. Mayor `r`: tiempo de contacto (`+0.6996`). |
| **Pérdida por Minuto (5–120 min)** | 24 | 0.1217 | 0.0137 | 11.28% | Meseta estable (5–85 min: 0.13 mg/L) y decaimiento activo en 85–120 min (`k₁ = 0.0079 min⁻¹`, `R² = 0.7984`, `t₁/₂ = 87.3 min`). |
| **Pérdida por Hora · T1 Base (0–24 h)** | 25 | 0.1212 | 0.0093 | 7.65% | Caída moderada de 0.13 a 0.11 mg/L (−15.4%); `k₁ = 0.0096 h⁻¹`, `t₁/₂ = 72.04 h`. |
| **Pérdida por Hora · T2 Ext. (0–22 h)** | 23* | 0.0807 | 0.0477 | 59.14% | Rango válido sin ceros: `k₁ = 0.0995 h⁻¹`, `R² = 0.7759`, `t₁/₂ = 6.97 h`. |

*\*En la serie T2 se excluyeron `t = 23` y `t = 24 h` (O₃ = 0 mg/L) en el ajuste de primer orden para evitar errores por `ln(0)`.*

---

## 🔍 Auditoría de Datos y Lecciones Aprendidas

Durante la revisión técnica del proyecto en hoja de cálculo se detectaron y corrigieron los siguientes errores:

- **Tamaño de muestra real (`n = 28` vs. `30`):** En operación continua faltaban las muestras #5 y #8; se corrigió el divisor para evitar sesgos en medias y desviaciones.
- **Signo real en correlación de Pearson (`r`):** Se reemplazó el cálculo `SQRT(R²)` (que perdía el signo negativo) por `CORREL`.
- **Divisores de CV% en paros:** Se corrigieron discrepancias en Presión de llenado (Pausa: `18.51% → 0.81%`), Residual en torre (Reinicio: `0.03% → 6.55%`) y Turbidez (Reinicio: `1.53% → 15.06%`).
- **Errores `#NUM!` en cinética horaria:** Se protegió la transformación logarítmica `ln(C)` frente a valores iguales a cero y se corrigió la media de tiempo (`12.00 h` con `n = 25`).

---

## 📈 Visualizaciones

### Operación Continua (n = 28)
![Operación Continua](charts/01_operacion_continua.png)

### Paros de Producción: Pausa vs. Reinicio
![Paros de Producción](charts/02_paros_pearson.png)

### Pérdida de Ozono por Minuto (5–120 min)
![Pérdida por Minuto](charts/03_perdida_minuto.png)

### Pérdida de Ozono por Hora (T1 Base vs. T2 Extendida)
![Pérdida por Hora](charts/04_perdida_hora.png)

---

## 💡 Recomendaciones Clave

1. **Automatización del monitoreo:** Seguimiento en tiempo real de O₃ residual, potencia, flujo de aire, turbidez y SDT para reducir la variabilidad en la dosificación.
2. **Control de tiempos operativos:** Acercar el arranque real (15 min) a la meta de 10 min y mantener el tiempo entre ozonización y llenado por debajo de 9 min.
3. **Estabilidad fisicoquímica:** Mantener turbidez `< 0.20 NTU`, SDT `< 50 mg/L` y pH estable `< 6.5`.
4. **Higiene de datos:** Emplear fórmulas dinámicas auditables (`AVERAGE`, `CORREL` y validaciones contra ceros) en las bitácoras digitales.

---

## 🛠️ Herramientas y Estándares

- **Análisis y Visualización:** Microsoft Excel (fórmulas estadísticas y auditoría), Python (`pandas`, `matplotlib`, `numpy`).
- **Normatividad y Calidad:** NOM-201-SSA1-2015, ISO 22000, ISO/TS 22002-1, BPM (Buenas Prácticas de Manufactura), HACCP.

---

## 👤 Autor

**David Alexander Robles Pineda**  
Ingeniero Bioquímico | Especialidad en Inocuidad y Tecnología de los Alimentos | Maestría en Ciencia de Datos para Negocios  
📍 Culiacán, Sinaloa, México
