"""Tablero de control: superinteligencia y muestra del levantamiento de cargas."""

import json
import re
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "tablero.json"
FRASES = ROOT / "data" / "frases.json"

FONDO = "#0B1C33"
CAJA = "#12263F"
TEXTO = "#F4F7FB"
SUAVE = "#9BB0C9"
ACENTO = "#3D9EFF"

COLORES = {
    "si": "#3D9EFF",
    "servidor": "#E8C56B",
    "tercerizar": "#5DCAA5",
    "fuera": "#6E849C",
}
ETIQUETA = {
    "si": "Podría ser asumida por la Super Inteligencia",
    "servidor": "Permanece el servidor",
    "tercerizar": "Puede tercerizarse",
    "fuera": "Por fuera de las actividades de este nivel",
}

st.set_page_config(
    page_title="Tablero SI y cargas",
    page_icon="▣",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    f"""
    <style>
    .stApp {{ background: {FONDO}; color: {TEXTO}; }}
    [data-testid="stSidebar"] {{ background: #081628; }}
    .block-container {{ padding-top: 1.2rem; max-width: 1180px; }}
    h1, h2, h3 {{ color: {TEXTO}; letter-spacing: -0.02em; }}
    h1 {{ font-size: 1.35rem; font-weight: 650; line-height: 1.35; }}
    .nota {{ color: {SUAVE}; font-size: 0.95rem; line-height: 1.45; }}
    .rejilla {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 14px;
        margin: 4px 0 18px;
    }}
    .cajon {{
        background: {CAJA};
        border: 1px solid {ACENTO};
        border-radius: 18px;
        padding: 16px 18px 14px;
        min-height: 138px;
        overflow: visible;
    }}
    .cifra {{
        color: {ACENTO};
        font-size: 2.6rem;
        font-weight: 700;
        line-height: 1;
        white-space: nowrap;
    }}
    .unidad {{ color: {SUAVE}; font-size: 0.85rem; margin-top: 6px; }}
    .leyenda {{
        color: {TEXTO};
        font-size: 0.98rem;
        line-height: 1.35;
        margin-top: 10px;
    }}
    .aclaracion {{
        background: {CAJA};
        color: {SUAVE};
        border-radius: 12px;
        padding: 12px 16px;
        margin: 0 0 18px;
        font-size: 0.95rem;
        line-height: 1.45;
    }}
    .accion {{
        background: {CAJA};
        border-radius: 14px;
        padding: 12px 16px 8px;
        margin-bottom: 10px;
    }}
    .accion h3 {{
        margin: 0 0 6px;
        font-size: 1.02rem;
        color: {TEXTO};
    }}
    .accion li {{ color: {SUAVE}; line-height: 1.4; margin-bottom: 4px; }}
    .caja-gris {{
        background: #E4E7EC;
        color: #1C2430;
        border-radius: 12px;
        padding: 12px 14px;
        margin-top: 12px;
        font-size: 0.92rem;
        line-height: 1.45;
    }}
    div[data-testid="stDownloadButton"] button {{
        background: transparent;
        color: {ACENTO};
        border: 1px solid {ACENTO};
        border-radius: 999px;
        padding: 0.55rem 1.3rem;
        font-weight: 650;
    }}
    .contacto {{
        color: {SUAVE};
        font-size: 0.98rem;
        line-height: 1.5;
        margin-top: 14px;
    }}
    .contacto a {{ color: {ACENTO}; text-decoration: none; }}
    .pie {{ height: 8px; }}
    .ahorro {{
        background: {CAJA};
        border-left: 3px solid {ACENTO};
        border-radius: 12px;
        padding: 14px 16px;
        color: {TEXTO};
        line-height: 1.5;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def limpia(texto):
    texto = re.sub(r"\s+", " ", texto or "").strip(" .;")
    if len(texto) > 180:
        texto = texto[:180].rsplit(" ", 1)[0]
    if not texto:
        return ""
    return texto[0].upper() + texto[1:]


def tema(grafico):
    return (
        grafico.configure(background="transparent")
        .configure_view(strokeWidth=0)
        .configure_axis(
            labelColor=TEXTO,
            titleColor=SUAVE,
            gridColor="#1A3354",
            domainColor="#1A3354",
            labelLimit=520,
        )
        .configure_legend(labelColor=TEXTO, titleColor=TEXTO, orient="bottom", labelLimit=280)
    )


def cargar():
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    frases = json.loads(FRASES.read_text(encoding="utf-8")) if FRASES.exists() else {}
    actividades = pd.DataFrame(raw["actividades"])
    niveles = raw["niveles"]
    partes = []
    for nivel in niveles:
        for parte in nivel["partes"]:
            partes.append(
                {
                    "nivel": nivel["nombre"],
                    **parte,
                    "etiqueta": ETIQUETA[parte["grupo"]],
                }
            )
    return raw, actividades, niveles, pd.DataFrame(partes), frases


raw, actividades, niveles, partes, frases = cargar()
nombres = [n["nombre"] for n in niveles]

st.title(raw["titulo"])
st.markdown(f"<p class='nota'>{raw['fuente']}</p>", unsafe_allow_html=True)

with st.sidebar:
    st.image(str(ROOT / "static" / "logo.png"), use_container_width=True)
    st.header("Nivel")
    nivel = st.radio("Nivel jerárquico", nombres, label_visibility="collapsed")
    st.caption(
        "Las horas indicadas se obtuvieron de la muestra del levantamiento de cargas. "
        "Explican, entre otros aspectos, el tiempo de gestión que podría ser automatizado."
    )

fila = next(n for n in niveles if n["nombre"] == nivel)
st.subheader(f"Lo que hace el servidor. {nivel}")
for bloque in frases.get(nivel, []):
    dichas = [limpia(f) for f in bloque.get("frases", [])]
    dichas = [f for f in dichas if f][:3]
    items = "".join(f"<li>{f}</li>" for f in dichas)
    st.markdown(
        f"<div class='accion'><h3>{bloque['accion']}</h3><ul>{items}</ul></div>",
        unsafe_allow_html=True,
    )

horas = {p["grupo"]: p["horas"] for p in fila["partes"]}
cajones = [
    (horas.get("si", 0), "de cada 100 horas", "Podría ser asumida por la Super Inteligencia"),
    (horas.get("servidor", 0), "de cada 100 horas", "Permanecen en el servidor"),
]
if "tercerizar" in horas:
    cajones.append((horas["tercerizar"], "de cada 100 horas", "Pueden tercerizarse"))
cajones.append(((actividades.nivel == nivel).sum(), "actividades de este nivel", "Acciones registradas en la muestra"))

html = ["<div class='rejilla'>"]
for cifra, unidad, leyenda in cajones:
    html.append(
        "<div class='cajon'>"
        f"<div class='cifra'>{cifra}</div>"
        f"<div class='unidad'>{unidad}</div>"
        f"<div class='leyenda'>{leyenda}</div>"
        "</div>"
    )
html.append("</div>")
st.markdown("".join(html), unsafe_allow_html=True)
st.markdown(
    """
    <p class="aclaracion">
    La cantidad de actividades por nivel registradas en la muestra corresponde a la
    categorización o estandarización de múltiples acciones. En cada matriz del
    levantamiento de cargas, esas acciones se registraron en las entrevistas con los
    servidores. Para cada nivel jerárquico, las muestras evidencian que se registraron
    varias y extensas actividades, que se pudieron agrupar de acuerdo con la afinidad,
    la conexidad, la complejidad de la acción y las normas.
    </p>
    """,
    unsafe_allow_html=True,
)

st.subheader("De cada 100 horas, por nivel")
nota_fuera, grafica = st.columns([1, 1.15], gap="large")
with nota_fuera:
    st.markdown(
        """
        <div class="caja-gris">
        <strong>Por fuera de las actividades de este nivel</strong> son horas que la muestra
        del levantamiento de cargas registró en ese empleo, pero que no corresponden a lo
        que el Decreto 1083 de 2015, en el Capítulo 2, Funciones de los empleos según el
        nivel jerárquico, asigna a cada nivel jerárquico de los empleos. Entran ahí por un
        error del método. El levantamiento que aún avala el DAFP se apoya en estándares
        subjetivos: la persona estima su tiempo de acuerdo con su percepción y el verbo
        queda anotado en el cargo que declara en la entrevista, no en el cargo que tiene
        la competencia por norma. Ese método es obsoleto y debe sustituirse, porque
        permite inflar los tiempos y generar datos errados. Esas horas registradas no
        prueban que el empleo del respectivo nivel haga ese trabajo: solo muestran que
        en la entrevista del levantamiento de cargas se lo registró.
        </div>
        """,
        unsafe_allow_html=True,
    )
with grafica:
    comparar = partes.groupby(["nivel", "etiqueta", "grupo"], as_index=False)["horas"].sum()
    orden_grupo = ["si", "tercerizar", "servidor", "fuera"]
    comparar["orden"] = comparar["grupo"].map({g: i for i, g in enumerate(orden_grupo)})
    comparar["nivel"] = pd.Categorical(comparar["nivel"], nombres, ordered=True)
    barras = tema(
        alt.Chart(comparar)
        .mark_bar()
        .encode(
            y=alt.Y("nivel:N", title=None, sort=nombres),
            x=alt.X("horas:Q", title="Horas de cada 100", scale=alt.Scale(domain=[0, 100])),
            color=alt.Color(
                "etiqueta:N",
                title=None,
                scale=alt.Scale(
                    domain=[ETIQUETA[g] for g in orden_grupo],
                    range=[COLORES[g] for g in orden_grupo],
                ),
            ),
            order=alt.Order("orden:Q"),
            tooltip=["nivel", "etiqueta", "horas"],
        )
        .properties(height=420)
    )
    st.altair_chart(barras, use_container_width=True)

st.subheader(nivel)
detalle = partes[partes.nivel == nivel].copy()
detalle["orden"] = detalle["grupo"].map({g: i for i, g in enumerate(orden_grupo)})
una = tema(
    alt.Chart(detalle)
    .mark_bar(size=26)
    .encode(
        y=alt.Y("etiqueta:N", title=None, sort=alt.EncodingSortField(field="orden")),
        x=alt.X("horas:Q", title="Horas de cada 100"),
        color=alt.Color(
            "grupo:N",
            scale=alt.Scale(domain=list(COLORES), range=list(COLORES.values())),
            legend=None,
        ),
        tooltip=["nombre", "horas"],
    )
    .properties(height=220)
)
st.altair_chart(una, use_container_width=True)
st.markdown("**Qué permite explicar el ahorro**")
st.markdown(f"<div class='ahorro'>{fila['conclusion']}</div>", unsafe_allow_html=True)

st.subheader("Actividades en la muestra del levantamiento de cargas")
tabla = actividades[actividades.nivel == nivel].copy()
tabla["Dedicación"] = (tabla["dedicacion"] * 100).round(1)
tabla["Importancia"] = (tabla["importancia"] * 100).round(1)
tabla = tabla.rename(columns={"accion": "Actividad", "magnitud": "Magnitud del soporte"})
st.dataframe(
    tabla[["Actividad", "Dedicación", "Importancia", "Magnitud del soporte"]],
    use_container_width=True,
    hide_index=True,
    column_config={
        "Dedicación": st.column_config.NumberColumn(format="%.1f %%"),
        "Importancia": st.column_config.NumberColumn(format="%.1f %%"),
    },
)
st.caption(
    "Dedicación: parte de las horas del nivel en la muestra del levantamiento de cargas. "
    "Importancia: peso de la actividad en la propuesta. "
    "La magnitud dice si la Super Inteligencia ayuda la decisión o podría asumir la tarea repetitiva."
)

st.markdown("<div class='pie'></div>", unsafe_allow_html=True)
matriz = ROOT / "static" / "Matriz_analisis_SI.xlsx"
st.download_button(
    label="Descargar la matriz de análisis en Excel",
    data=matriz.read_bytes(),
    file_name="Matriz_analisis_SI.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)
st.markdown(
    """
    <p class="contacto">
    Para ampliar y/o consultar los datos oficiales registrados en la investigación,
    puedes contactarme en el chat de
    <a href="https://www.linkedin.com/in/daniel-ochoa-d8a" target="_blank" rel="noopener">LinkedIn</a>
    o por WhatsApp: Daniel8ASmartView.
    </p>
    """,
    unsafe_allow_html=True,
)
