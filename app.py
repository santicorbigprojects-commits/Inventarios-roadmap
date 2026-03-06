import streamlit as st
import json

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Roadmap Rikos · Optimización de Inventarios",
    page_icon="📦",
    layout="centered",
)

# ── CUSTOM CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0D1B2A;
    color: #FFFFFF;
}

.block-container { padding-top: 2rem; max-width: 780px; }

h1, h2, h3 { font-family: 'Syne', sans-serif !important; }

.eyebrow {
    font-family: 'Syne', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 4px;
    color: #F4A261;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.phase-header {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 17px;
}

.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    margin-left: 10px;
}
.badge-done     { background: rgba(14,124,123,0.3); color: #4DD9D8; }
.badge-progress { background: rgba(244,162,97,0.2); color: #F4A261; }
.badge-pending  { background: rgba(255,255,255,0.08); color: #8899A6; }

.output-box {
    background: rgba(255,255,255,0.05);
    border-left: 3px solid #F4A261;
    border-radius: 0 10px 10px 0;
    padding: 12px 16px;
    font-size: 13px;
    color: #DDE4EC;
    margin-top: 8px;
}

.context-box {
    background: rgba(255,255,255,0.03);
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 12px;
    color: #8899A6;
    line-height: 1.7;
    margin-bottom: 12px;
}

.progress-label {
    font-family: 'Syne', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #8899A6;
    text-transform: uppercase;
}

/* Ocultar elementos de Streamlit que no queremos */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ── DATOS DEL ROADMAP ────────────────────────────────────────────────────────
PHASES = [
    {
        "id": "f1",
        "code": "F1",
        "title": "Validación de Consumo",
        "duration": "1 semana",
        "color": "#0E7C7B",
        "objective": "Tener un consumo confiable por producto y por local.",
        "context": (
            "Ya corregiste el error de turnos (mañana/tarde) y enviaste el archivo a Johana. "
            "Estás esperando las correcciones de escandallos para recalcular el consumo real."
        ),
        "tasks": [
            {"id": "1a", "text": "Corregir error de turnos en el cálculo de variación de inventarios", "default": True},
            {"id": "1b", "text": "Enviar archivo de descuadres a Johana para corrección de escandallos", "default": True},
            {"id": "1c", "text": "Esperar correcciones de Johana (unidades, conversiones, descripciones)", "default": False},
            {"id": "1d", "text": "Recalcular consumo diario promedio por producto × local (mín. 3–4 semanas)", "default": False},
            {"id": "1e", "text": "Documentar productos con descuadre inexplicable (marcar como 'pendientes')", "default": False},
        ],
        "output": "Tabla de consumo diario promedio por producto × local",
    },
    {
        "id": "f2",
        "code": "F2",
        "title": "Diagnóstico de Inventarios",
        "duration": "1–2 semanas",
        "color": "#1B4F72",
        "objective": "Identificar dónde hay sobrestock y en qué productos.",
        "context": (
            "Cruzar el Doc 2 del obrador (producción, ventas, desviación) con los datos de Gstock. "
            "Las entregas son 2×/semana en lotes, lo que define el lead time (~3.5 días). "
            "Cualquier producto con más de ~4.5 días de inventario es candidato a reducir."
        ),
        "tasks": [
            {"id": "2a", "text": "Explorar y mapear el formato del Doc 2 (reporte semanal del obrador)", "default": False},
            {"id": "2b", "text": "Seleccionar 5–8 productos piloto (proteínas y salsas base de mayor costo/volumen)", "default": False},
            {"id": "2c", "text": "Estimar stock en tienda: entradas (entregas) − salidas teóricas (consumo)", "default": False},
            {"id": "2d", "text": "Construir tabla diagnóstico: Producto | Consumo diario | Producción semanal | Stock estimado | Días inventario", "default": False},
            {"id": "2e", "text": "Identificar sobrestock en tienda (días inventario > 4.5 días)", "default": False},
            {"id": "2f", "text": "Identificar sobreproducción en obrador (producción semanal > consumo semanal real)", "default": False},
        ],
        "output": "Tabla diagnóstico con flag de sobrestock / sobreproducción por producto",
    },
    {
        "id": "f3",
        "code": "F3",
        "title": "Política de Inventarios",
        "duration": "1 semana",
        "color": "#6C3483",
        "objective": "Definir cuánto debe tener cada tienda de cada producto del obrador.",
        "context": (
            "Con entregas 2×/semana, el lead time es ~3.5 días. "
            "El stock de seguridad depende de la variabilidad del consumo, no solo del promedio. "
            "Empieza con los productos del piloto antes de aplicarlo a todos los SKUs."
        ),
        "tasks": [
            {"id": "3a", "text": "Calcular desviación estándar del consumo por producto (variabilidad)", "default": False},
            {"id": "3b", "text": "Calcular stock de seguridad = Z × desviación estándar × √(lead time)", "default": False},
            {"id": "3c", "text": "Definir stock mínimo = consumo promedio diario × días entre entregas + stock seguridad", "default": False},
            {"id": "3d", "text": "Definir stock máximo = stock mínimo × 1.5", "default": False},
            {"id": "3e", "text": "Construir tabla de política: mínimo, máximo y punto de reorden por producto × local", "default": False},
            {"id": "3f", "text": "Validar política con Johana y Thalía antes de aplicar", "default": False},
        ],
        "output": "Tabla de política de inventarios: stock mínimo, máximo y punto de reorden",
    },
    {
        "id": "f4",
        "code": "F4",
        "title": "Ajuste de Producción del Obrador",
        "duration": "1 semana",
        "color": "#D4834A",
        "objective": "Proveer a Johana la tabla de ajuste para que reduzca los lotes a la demanda real.",
        "context": (
            "Tu rol es entregar la tabla con recomendaciones. "
            "La decisión y ejecución es de Johana en el Centro de Producción. "
            "Considera las mermas del Doc 1 al calcular la demanda real."
        ),
        "tasks": [
            {"id": "4a", "text": "Construir tabla: Producto | Producción actual | Demanda real | Diferencia | Recomendación", "default": False},
            {"id": "4b", "text": "Identificar productos con sobreproducción consistente (≥2 semanas consecutivas)", "default": False},
            {"id": "4c", "text": "Ajustar demanda real por merma usando datos del Doc 1", "default": False},
            {"id": "4d", "text": "Presentar tabla de ajuste a Johana con recomendaciones de reducción de lote", "default": False},
            {"id": "4e", "text": "Acordar nuevo plan de producción semanal con Johana", "default": False},
        ],
        "output": "Tabla de ajuste de producción con recomendaciones aprobadas por Johana",
    },
    {
        "id": "f5",
        "code": "F5",
        "title": "Implementación y Medición",
        "duration": "Revisión quincenal",
        "color": "#C0392B",
        "objective": "Validar que los ajustes funcionaron y cuantificar el ahorro generado.",
        "context": (
            "Punto de partida conocido: stock del obrador ~S/11,000. "
            "El Doc 2 (reporte semanal) es el termómetro principal. "
            "Una vez validado en Icaria, escalar la política a todos los locales Rikos."
        ),
        "tasks": [
            {"id": "5a", "text": "Definir métrica de éxito: reducir inventario de S/11,000 a S/X en N semanas", "default": False},
            {"id": "5b", "text": "Establecer revisión quincenal usando el Doc 2 como base de seguimiento", "default": False},
            {"id": "5c", "text": "Comparar producción vs demanda real antes y después de ajustes", "default": False},
            {"id": "5d", "text": "Documentar ahorro generado (S/ liberados de inventario)", "default": False},
            {"id": "5e", "text": "Escalar política validada de Icaria a los demás locales Rikos", "default": False},
        ],
        "output": "Reporte de cierre con ahorro cuantificado y política replicable a todos los locales",
    },
]


# ── SESSION STATE (memoria de checkboxes) ────────────────────────────────────
# Streamlit pierde el estado al recargar, así que guardamos en session_state
for phase in PHASES:
    for task in phase["tasks"]:
        key = f"task_{task['id']}"
        if key not in st.session_state:
            st.session_state[key] = task["default"]


# ── HELPER: calcular progreso de una fase ───────────────────────────────────
def phase_progress(phase):
    total = len(phase["tasks"])
    done = sum(1 for t in phase["tasks"] if st.session_state.get(f"task_{t['id']}", False))
    return done, total


def phase_status(done, total):
    if done == total:
        return "done"
    elif done > 0:
        return "in-progress"
    return "pending"


def status_badge(status):
    labels = {"done": "Completada", "in-progress": "En curso", "pending": "Pendiente"}
    css = {"done": "badge-done", "in-progress": "badge-progress", "pending": "badge-pending"}
    return f'<span class="badge {css[status]}">{labels[status]}</span>'


# ── HEADER ───────────────────────────────────────────────────────────────────
st.markdown('<div class="eyebrow">Rikos · Grupo Ceviche</div>', unsafe_allow_html=True)
st.markdown("## Roadmap de Optimización\n### de Inventarios del Obrador")

# Progreso global
all_tasks = [t for p in PHASES for t in p["tasks"]]
total_global = len(all_tasks)
done_global = sum(1 for t in all_tasks if st.session_state.get(f"task_{t['id']}", False))
pct = int(done_global / total_global * 100)

st.markdown('<p class="progress-label">Progreso global</p>', unsafe_allow_html=True)
col1, col2 = st.columns([5, 1])
with col1:
    st.progress(done_global / total_global)
with col2:
    st.markdown(f"**{pct}%**")

st.caption(f"{done_global} de {total_global} tareas completadas")
st.divider()


# ── FASES ────────────────────────────────────────────────────────────────────
for phase in PHASES:
    done, total = phase_progress(phase)
    status = phase_status(done, total)

    badge_html = status_badge(status)
    label = f"{phase['code']} · {phase['title']}  —  {done}/{total} tareas  ⏱ {phase['duration']}"

    with st.expander(label, expanded=(phase["id"] == "f1")):

        # Estado + objetivo
        st.markdown(
            f'{badge_html} <span class="phase-header">{phase["title"]}</span>',
            unsafe_allow_html=True,
        )
        st.markdown(f"**🎯 Objetivo:** {phase['objective']}")

        # Contexto
        st.markdown(
            f'<div class="context-box">📌 {phase["context"]}</div>',
            unsafe_allow_html=True,
        )

        # Barra de progreso de la fase
        st.progress(done / total if total else 0)

        # Tareas
        st.markdown("**Tareas:**")
        for task in phase["tasks"]:
            key = f"task_{task['id']}"
            st.checkbox(task["text"], key=key)

        # Output esperado
        st.markdown(
            f'<div class="output-box">📤 <strong>Output esperado:</strong> {phase["output"]}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)


# ── FOOTER ───────────────────────────────────────────────────────────────────
st.divider()
st.caption("Proyecto de reducción de inventarios · Obrador → Locales Rikos · Grupo Ceviche")
