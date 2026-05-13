# 🌿 Simulador Agronómico · Caña de Azúcar
**Valle del Cauca, Colombia | Análisis Técnico-Financiero en COP**

---

## Descripción del Proyecto

Suite de dos aplicaciones Streamlit para evaluar el impacto técnico y económico de tratamientos agronómicos en cultivos de caña de azúcar.

### App 1 — `app.py` · Dashboard ROI Paquete Tecnológico
- Comparativo completo Manejo Tradicional vs Optimizado
- KPIs: TCH, sacarosa, precio liquidación, margen/ha, ROI, B/C ratio
- 4 gráficos: barras, waterfall, pie origen del ingreso, curva de sensibilidad
- Tabla de análisis de sensibilidad por precio de tonelada

### App 2 — `simulador_foliar_cana.py` · Simulador 3 Tratamientos Foliares
- **Checkbox T1 — Formulación de Arranque:** +$170,000/ha → +20% tallos → +17% TCH
- **Checkbox T2 — Bioestimulación:** +$210,000/ha → +18 cm altura → +14.76% TCH  
- **Checkbox T3 — Acumulador de Sacarosa (Madurador):** +$120,000/ha → +2 pp sacarosa
- Resultados dinámicos en tiempo real al activar/desactivar tratamientos
- 4 gráficos interactivos + tabla detallada + supuestos agronómicos documentados

---

## Datos Base del Modelo

| Parámetro | Valor |
|-----------|-------|
| Precio base por tonelada | $98,600 COP/ton |
| Bono por pp de sacarosa | $6,500 COP/ton·pp (PCSAV 2024) |
| TCH conservador | 115 ton/ha |
| Sacarosa base | 12.75% |
| Costo cosecha C+A+T | $27,000 COP/ton |
| Costo producción base | $6,300,000 COP/ha |

## Supuestos Agronómicos

| Beneficio | Factor | Fuente |
|-----------|--------|--------|
| +20% tallos → TCH | × 0.85 (competencia intraespecífica) = +17% TCH | Cenicaña 2019-2023 |
| +18 cm altura → TCH | × 0.0082 × 18 cm = +14.76% TCH | Modelo alométrico Valle del Cauca |
| +2 pp sacarosa | Directo al precio de liquidación vía bono | PCSAV 2024 |

---

## Despliegue en Streamlit Cloud

### Opción A — App del Simulador Foliar (recomendado para empezar)
```bash
# 1. Sube estos archivos a GitHub en un repositorio público o privado:
#    simulador_foliar_cana.py
#    requirements.txt

# 2. En https://share.streamlit.io/ haz clic en "New app"
# 3. Selecciona tu repositorio
# 4. Main file path: simulador_foliar_cana.py
# 5. Haz clic en "Deploy"
```

### Opción B — Dashboard ROI
```bash
# Mismo proceso, Main file path: app.py
```

### Ejecución local
```bash
pip install -r requirements.txt
streamlit run simulador_foliar_cana.py
# o
streamlit run app.py
```

---

## Stack Tecnológico
- **Python 3.12** · Streamlit · Plotly · Pandas · NumPy
- **Diseño visual:** IBM Plex Sans/Mono, paleta verde oscuro `#0B5C45` / verde `#1D9E75`, fondo crema `#F5F4F0`

## Fuentes
- Cenicaña, Informe Técnico 2019-2023
- PCSAV (Programa Caña Sur del Valle) 2024
- Modelo alométrico Valle del Cauca — CIAT 2021
