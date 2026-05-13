"""
app.py — ROI Dashboard: Paquete Tecnológico Caña de Azúcar
Valle del Cauca, Colombia | COP
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

# ─── Configuración de página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="ROI Paquete Tecnológico · Caña de Azúcar",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Paleta & tipografía ───────────────────────────────────────────────────────
VERDE_OSCURO  = "#0B5C45"
VERDE         = "#1D9E75"
VERDE_CLARO   = "#4DC9A0"
CREMA         = "#F5F4F0"
DORADO        = "#C8A951"
GRIS_TEXTO    = "#2D3748"
ROJO_SUAVE    = "#C0392B"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'IBM Plex Sans', sans-serif;
    background-color: {CREMA};
    color: {GRIS_TEXTO};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background-color: {VERDE_OSCURO};
    color: white;
}}
section[data-testid="stSidebar"] * {{
    color: white !important;
}}
section[data-testid="stSidebar"] .stSlider > div > div > div > div {{
    background-color: {VERDE_CLARO};
}}

/* Header principal */
.main-header {{
    background: linear-gradient(135deg, {VERDE_OSCURO} 0%, {VERDE} 100%);
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 28px;
    color: white;
}}
.main-header h1 {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.9rem;
    font-weight: 600;
    margin: 0;
    letter-spacing: -0.5px;
}}
.main-header p {{
    font-size: 0.95rem;
    opacity: 0.85;
    margin: 6px 0 0 0;
}}

/* KPI cards */
.kpi-card {{
    background: white;
    border-radius: 14px;
    padding: 20px 22px;
    border-left: 5px solid {VERDE};
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    margin-bottom: 12px;
}}
.kpi-card.gold {{
    border-left-color: {DORADO};
}}
.kpi-card.red {{
    border-left-color: {ROJO_SUAVE};
}}
.kpi-label {{
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #6B7280;
    margin-bottom: 4px;
}}
.kpi-value {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.7rem;
    font-weight: 600;
    color: {VERDE_OSCURO};
    line-height: 1.1;
}}
.kpi-delta {{
    font-size: 0.8rem;
    color: {VERDE};
    margin-top: 4px;
    font-weight: 600;
}}
.kpi-delta.neg {{
    color: {ROJO_SUAVE};
}}

/* Section titles */
.section-title {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: {VERDE_OSCURO};
    border-bottom: 2px solid {VERDE};
    padding-bottom: 6px;
    margin: 24px 0 16px 0;
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
    background-color: white;
    border-radius: 10px;
    padding: 4px;
}}
.stTabs [data-baseweb="tab"] {{
    font-family: 'IBM Plex Sans', sans-serif;
    font-weight: 600;
    color: {GRIS_TEXTO};
}}
.stTabs [aria-selected="true"] {{
    background-color: {VERDE_OSCURO} !important;
    color: white !important;
    border-radius: 8px;
}}

/* Sidebar labels */
.sidebar-label {{
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    opacity: 0.75;
}}

div[data-testid="metric-container"] {{
    background-color: white;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}}

.insight-box {{
    background: linear-gradient(135deg, {VERDE_OSCURO}15, {VERDE}10);
    border: 1px solid {VERDE}40;
    border-radius: 12px;
    padding: 18px 22px;
    margin-top: 8px;
}}
.insight-box p {{ margin: 4px 0; font-size: 0.92rem; }}
</style>
""", unsafe_allow_html=True)

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="main-header">
  <h1>🌿 Dashboard ROI · Paquete Tecnológico</h1>
  <p>Caña de Azúcar · Valle del Cauca, Colombia &nbsp;|&nbsp; Análisis en COP/ha &nbsp;|&nbsp; Datos PCSAV 2024 · Cenicaña 2023</p>
</div>
""", unsafe_allow_html=True)

# ─── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Parámetros Base")
    st.markdown("---")

    st.markdown('<p class="sidebar-label">Escala del análisis</p>', unsafe_allow_html=True)
    hectareas = st.slider("Hectáreas totales", 500, 5000, 2000, 100, format="%d ha")

    st.markdown("---")
    st.markdown("**📊 Parámetros Agronómicos**")

    tch_base = st.slider("TCH Base (ton/ha)", 80, 150, 115, 1, format="%d TCH")
    sacarosa_base = st.slider("Sacarosa Base (%)", 10.0, 15.0, 12.75, 0.05, format="%.2f %%")

    st.markdown("---")
    st.markdown("**💰 Precios del Ingenio**")

    precio_ton = st.number_input("Precio base por tonelada (COP/ton)", value=98600, step=100, format="%d")
    bono_pp = st.number_input("Bono por punto de sacarosa (COP/ton·pp)", value=6500, step=100, format="%d")

    st.markdown("---")
    st.markdown("**🏭 Costos**")

    costo_base_ha = st.number_input("Costo producción base (COP/ha)", value=6_300_000, step=50_000, format="%d")
    costo_cosecha_ton = st.number_input("Costo cosecha C+A+T (COP/ton)", value=27000, step=500, format="%d")

    st.markdown("---")
    st.markdown("**🧪 Paquete Tecnológico**")

    costo_paquete_ha = st.number_input("Costo paquete tecnológico (COP/ha)", value=600_000, step=10_000, format="%d")

    st.markdown("---")
    st.markdown('<div style="opacity:0.6;font-size:0.78rem;">Supuestos Cenicaña / PCSAV 2024</div>', unsafe_allow_html=True)

# ─── Cálculos ─────────────────────────────────────────────────────────────────
# Factor conversión tallos → TCH (Cenicaña 2019-2023): descuento 15% por competencia intraespecífica
# Factor altura → TCH: modelo alométrico Valle del Cauca (+18cm × 0.0082 = +14.76% TCH)
# Sacarosa: +2 pp directo al precio de liquidación vía bono

TCH_FACTOR_TALLOS  = 0.20 * 0.85   # +20% tallos × 0.85 = +17% TCH
TCH_FACTOR_ALTURA  = 18 * 0.0082   # +14.76% TCH
SACAROSA_DELTA     = 2.0            # puntos porcentuales

# Manejo Tradicional
tch_trad      = tch_base
sacarosa_trad = sacarosa_base
precio_liq_trad = precio_ton + bono_pp * max(0, sacarosa_trad - 11.0)
ingreso_bruto_trad = tch_trad * precio_liq_trad
costo_cosecha_trad = tch_trad * costo_cosecha_ton
costo_total_trad   = costo_base_ha + costo_cosecha_trad
margen_trad        = ingreso_bruto_trad - costo_total_trad

# Manejo Optimizado
tch_opt_factor = 1 + TCH_FACTOR_TALLOS + TCH_FACTOR_ALTURA
tch_opt        = tch_base * tch_opt_factor
sacarosa_opt   = sacarosa_base + SACAROSA_DELTA
precio_liq_opt = precio_ton + bono_pp * max(0, sacarosa_opt - 11.0)
ingreso_bruto_opt = tch_opt * precio_liq_opt
costo_cosecha_opt = tch_opt * costo_cosecha_ton
costo_total_opt   = costo_base_ha + costo_paquete_ha + costo_cosecha_opt
margen_opt        = ingreso_bruto_opt - costo_total_opt

# Deltas
delta_tch     = tch_opt - tch_trad
delta_sac     = sacarosa_opt - sacarosa_trad
delta_ingreso = ingreso_bruto_opt - ingreso_bruto_trad
delta_costo   = costo_total_opt - costo_total_trad
delta_margen  = margen_opt - margen_trad
roi           = (delta_margen / costo_paquete_ha) * 100 if costo_paquete_ha > 0 else 0
bc_ratio      = delta_margen / costo_paquete_ha if costo_paquete_ha > 0 else 0

# Escala
delta_margen_total = delta_margen * hectareas

# ─── KPIs principales ─────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Comparativo: Manejo Tradicional vs Optimizado</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

def fmt_cop(v): return f"${v:,.0f}"
def fmt_pct(v): return f"{v:+.1f}%"

with col1:
    st.markdown(f"""
    <div class="kpi-card">
      <div class="kpi-label">TCH Optimizado</div>
      <div class="kpi-value">{tch_opt:.1f}</div>
      <div class="kpi-delta">▲ {delta_tch:.1f} ton/ha vs base {tch_trad:.0f}</div>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
      <div class="kpi-label">Sacarosa Optimizada</div>
      <div class="kpi-value">{sacarosa_opt:.2f}%</div>
      <div class="kpi-delta">▲ +{delta_sac:.1f} pp vs base {sacarosa_trad:.2f}%</div>
    </div>""", unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card gold">
      <div class="kpi-label">Margen Extra / ha</div>
      <div class="kpi-value">{fmt_cop(delta_margen)}</div>
      <div class="kpi-delta">Ingreso adicional neto por hectárea</div>
    </div>""", unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card gold">
      <div class="kpi-label">ROI del Paquete</div>
      <div class="kpi-value">{roi:.0f}%</div>
      <div class="kpi-delta">B/C ratio: {bc_ratio:.1f}x · {fmt_cop(delta_margen_total)} en {hectareas:,} ha</div>
    </div>""", unsafe_allow_html=True)

# ─── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📊 Gráficos Comparativos", "📋 Tabla Resumen", "🔬 Sensibilidad de Precio"])

with tab1:
    c1, c2 = st.columns(2)

    # Barras Ingreso/Costo
    with c1:
        fig_bar = go.Figure()
        escenarios = ["Manejo Tradicional", "Manejo Optimizado"]
        ingresos = [ingreso_bruto_trad, ingreso_bruto_opt]
        costos   = [costo_total_trad, costo_total_opt]
        margenes = [margen_trad, margen_opt]

        fig_bar.add_trace(go.Bar(name="Ingresos Brutos", x=escenarios, y=ingresos,
                                  marker_color=[VERDE_CLARO, VERDE], text=[fmt_cop(v) for v in ingresos],
                                  textposition="outside"))
        fig_bar.add_trace(go.Bar(name="Costos Totales", x=escenarios, y=costos,
                                  marker_color=["#E5C49A", DORADO], text=[fmt_cop(v) for v in costos],
                                  textposition="outside"))
        fig_bar.update_layout(
            title="Ingresos vs Costos por Hectárea", barmode="group",
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="IBM Plex Sans"), yaxis_tickformat="$,.0f",
            legend=dict(orientation="h", y=-0.15), height=380,
            yaxis=dict(range=[0, max(ingresos)*1.25])
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    # Waterfall rentabilidad
    with c2:
        fig_wf = go.Figure(go.Waterfall(
            orientation="v",
            measure=["absolute", "relative", "relative", "relative", "total"],
            x=["Margen Base", "+TCH (tallos)", "+TCH (altura)", "+Sacarosa", "Margen Optimizado"],
            y=[
                margen_trad,
                tch_trad * TCH_FACTOR_TALLOS * precio_liq_opt - tch_trad * TCH_FACTOR_TALLOS * costo_cosecha_ton,
                tch_trad * TCH_FACTOR_ALTURA * precio_liq_opt - tch_trad * TCH_FACTOR_ALTURA * costo_cosecha_ton,
                tch_opt * (precio_liq_opt - precio_liq_trad),
                0
            ],
            connector=dict(line=dict(color=VERDE_OSCURO, width=1.5)),
            increasing=dict(marker=dict(color=VERDE)),
            decreasing=dict(marker=dict(color=ROJO_SUAVE)),
            totals=dict(marker=dict(color=DORADO)),
            texttemplate="$%{y:,.0f}",
            textposition="outside",
        ))
        fig_wf.update_layout(
            title="Cascada de Rentabilidad / ha",
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="IBM Plex Sans"),
            yaxis_tickformat="$,.0f", height=380
        )
        st.plotly_chart(fig_wf, use_container_width=True)

    c3, c4 = st.columns(2)

    # Pie origen del ingreso extra
    with c3:
        ingreso_extra_tallos = tch_trad * TCH_FACTOR_TALLOS * precio_liq_opt
        ingreso_extra_altura = tch_trad * TCH_FACTOR_ALTURA * precio_liq_opt
        ingreso_extra_sac    = tch_opt * (precio_liq_opt - precio_liq_trad)

        fig_pie = go.Figure(go.Pie(
            labels=["Formulación Arranque\n(+tallos)", "Bioestimulación\n(+altura)", "Acumulador Sacarosa\n(+2pp)"],
            values=[ingreso_extra_tallos, ingreso_extra_altura, ingreso_extra_sac],
            hole=0.45,
            marker_colors=[VERDE_OSCURO, VERDE, DORADO],
            textinfo="label+percent",
            textfont=dict(family="IBM Plex Sans", size=11),
        ))
        fig_pie.update_layout(
            title="Origen del Ingreso Extra", paper_bgcolor="white",
            font=dict(family="IBM Plex Sans"), height=360,
            legend=dict(orientation="h", y=-0.15)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    # Curva sensibilidad precio ton
    with c4:
        precios_rango = np.linspace(60000, 140000, 60)
        margenes_trad_rango = [tch_trad * (p + bono_pp * max(0, sacarosa_trad - 11)) - costo_total_trad for p in precios_rango]
        margenes_opt_rango  = [tch_opt  * (p + bono_pp * max(0, sacarosa_opt  - 11)) - costo_total_opt  for p in precios_rango]

        fig_sens = go.Figure()
        fig_sens.add_trace(go.Scatter(x=precios_rango, y=margenes_trad_rango, name="Tradicional",
                                       line=dict(color=VERDE_CLARO, width=2, dash="dot")))
        fig_sens.add_trace(go.Scatter(x=precios_rango, y=margenes_opt_rango, name="Optimizado",
                                       line=dict(color=VERDE_OSCURO, width=3)))
        fig_sens.add_vline(x=precio_ton, line_dash="dash", line_color=DORADO,
                            annotation_text=f"Precio actual\n${precio_ton:,}", annotation_font_size=10)
        fig_sens.add_hline(y=0, line_dash="dot", line_color=ROJO_SUAVE)
        fig_sens.update_layout(
            title="Sensibilidad: Margen vs Precio por Tonelada",
            xaxis_title="COP/ton", yaxis_title="Margen/ha (COP)",
            paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="IBM Plex Sans"),
            yaxis_tickformat="$,.0f", xaxis_tickformat="$,.0f",
            height=360, legend=dict(orientation="h", y=-0.15)
        )
        st.plotly_chart(fig_sens, use_container_width=True)

with tab2:
    df = pd.DataFrame({
        "Parámetro": [
            "TCH (ton/ha)", "Sacarosa (%)", "Precio liquidación (COP/ton)",
            "Ingreso Bruto (COP/ha)", "Costo Producción (COP/ha)",
            "Costo Cosecha C+A+T (COP/ha)", "Costo Paquete Tecnológico (COP/ha)",
            "Costo Total (COP/ha)", "Margen Neto (COP/ha)", "ROI Paquete (%)", "Ratio B/C"
        ],
        "Manejo Tradicional": [
            f"{tch_trad:.1f}", f"{sacarosa_trad:.2f}%", fmt_cop(precio_liq_trad),
            fmt_cop(ingreso_bruto_trad), fmt_cop(costo_base_ha),
            fmt_cop(costo_cosecha_trad), "—",
            fmt_cop(costo_total_trad), fmt_cop(margen_trad), "—", "—"
        ],
        "Manejo Optimizado": [
            f"{tch_opt:.1f}", f"{sacarosa_opt:.2f}%", fmt_cop(precio_liq_opt),
            fmt_cop(ingreso_bruto_opt), fmt_cop(costo_base_ha),
            fmt_cop(costo_cosecha_opt), fmt_cop(costo_paquete_ha),
            fmt_cop(costo_total_opt), fmt_cop(margen_opt), f"{roi:.0f}%", f"{bc_ratio:.2f}x"
        ],
        "Delta": [
            f"+{delta_tch:.1f} ton", f"+{delta_sac:.1f} pp", fmt_cop(precio_liq_opt - precio_liq_trad),
            fmt_cop(delta_ingreso), "—", fmt_cop(costo_cosecha_opt - costo_cosecha_trad),
            fmt_cop(costo_paquete_ha),
            fmt_cop(delta_costo), fmt_cop(delta_margen), f"{roi:.0f}%", f"{bc_ratio:.2f}x"
        ]
    })
    st.dataframe(df.set_index("Parámetro"), use_container_width=True)

    st.markdown(f"""
    <div class="insight-box">
      <p>📐 <strong>Supuesto tallos → TCH:</strong> +20% tallos × factor 0.85 (competencia intraespecífica, Cenicaña 2019-23) = +{TCH_FACTOR_TALLOS*100:.0f}% TCH</p>
      <p>📐 <strong>Supuesto altura → TCH:</strong> +18 cm × 0.0082 (modelo alométrico Valle del Cauca) = +{TCH_FACTOR_ALTURA*100:.2f}% TCH</p>
      <p>📐 <strong>Supuesto sacarosa:</strong> +2 pp directo vía bono PCSAV 2024 = +{fmt_cop(bono_pp*2)} por tonelada cosechada</p>
      <p>💡 <strong>Escala total ({hectareas:,} ha):</strong> Margen adicional = <strong>{fmt_cop(delta_margen_total)} COP</strong></p>
    </div>
    """, unsafe_allow_html=True)

with tab3:
    precios_sens = [70000, 80000, 90000, 98600, 110000, 120000, 130000]
    rows = []
    for p in precios_sens:
        pl_t = p + bono_pp * max(0, sacarosa_trad - 11)
        pl_o = p + bono_pp * max(0, sacarosa_opt - 11)
        m_t = tch_trad * pl_t - costo_total_trad
        m_o = tch_opt  * pl_o - costo_total_opt
        delta_m = m_o - m_t
        roi_s = (delta_m / costo_paquete_ha) * 100 if costo_paquete_ha > 0 else 0
        rows.append({
            "Precio (COP/ton)": fmt_cop(p),
            "Margen Trad (COP/ha)": fmt_cop(m_t),
            "Margen Opt (COP/ha)": fmt_cop(m_o),
            "Delta Margen (COP/ha)": fmt_cop(delta_m),
            "ROI Paquete": f"{roi_s:.0f}%",
            "B/C": f"{delta_m/costo_paquete_ha:.2f}x" if costo_paquete_ha > 0 else "—"
        })

    df_sens = pd.DataFrame(rows)
    st.dataframe(df_sens.set_index("Precio (COP/ton)"), use_container_width=True)

# Footer
st.markdown(f"""
<div style="text-align:center;margin-top:40px;opacity:0.5;font-size:0.78rem;font-family:'IBM Plex Mono',monospace;">
  Datos de referencia: Cenicaña 2019-2023 · PCSAV 2024 · Valle del Cauca, Colombia
</div>
""", unsafe_allow_html=True)
