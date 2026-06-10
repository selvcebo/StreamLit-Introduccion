import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Reportes", page_icon="📊", layout="wide")

st.title("📊 Reportes Generales")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📈 Ventas", use_container_width=True):
        st.session_state.menu = "ventas"
with col2:
    if st.button("🏆 Top Productos", use_container_width=True):
        st.session_state.menu = "top"
with col3:
    if st.button("👥 Clientes vs Productos", use_container_width=True):
        st.session_state.menu = "comparativa"

st.divider()


@st.cache_data
def cargar_clientes():
    return pd.DataFrame({
        "ID": [1, 2, 3, 4, 5],
        "Nombre": ["Ana García", "Luis Pérez", "María Torres", "Carlos Ruiz", "Sofía Mendoza"],
        "Ciudad": ["Medellín", "Bogotá", "Cali", "Barranquilla", "Medellín"],
        "Ventas": [12500, 8700, 15400, 6200, 14300],
        "Antigüedad_meses": [24, 15, 36, 8, 42]
    })


@st.cache_data
def cargar_productos():
    return pd.DataFrame({
        "ID": [1, 2, 3, 4, 5],
        "Nombre": ["Producto A", "Producto B", "Producto C", "Producto D", "Producto E"],
        "Categoría": ["Electrónica", "Ropa", "Hogar", "Deportes", "Libros"],
        "Ventas": [12500, 8700, 15400, 6200, 14300],
        "Antigüedad_meses": [24, 15, 36, 8, 42]
    })


df_clientes = cargar_clientes()
df_productos = cargar_productos()

st.image("https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=800&h=200&fit=crop",
         caption="Panel de Reportes", use_container_width=True)

menu_actual = st.session_state.get("menu", "ventas")

if menu_actual == "ventas":
    st.subheader("📈 Reporte de Ventas")

    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    with col_m1:
        st.metric("Total Clientes", len(df_clientes))
    with col_m2:
        st.metric("Total Productos", len(df_productos))
    with col_m3:
        st.metric("Ventas Clientes", f"${df_clientes['Ventas'].sum():,.0f}")
    with col_m4:
        st.metric("Ventas Productos", f"${df_productos['Ventas'].sum():,.0f}")

    st.divider()

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    ventas_ciudad = df_clientes.groupby("Ciudad")["Ventas"].sum()
    ventas_ciudad.plot(kind="bar", color="steelblue", ax=axes[0])
    axes[0].set_title("Ventas por Ciudad", fontsize=13)
    axes[0].set_ylabel("Ventas (USD)")
    axes[0].tick_params(axis="x", rotation=30)
    for i, v in enumerate(ventas_ciudad):
        axes[0].text(i, v + 150, f"${v:,.0f}", ha="center", fontsize=9)

    ventas_cat = df_productos.groupby("Categoría")["Ventas"].sum()
    ventas_cat.plot(kind="bar", color="darkorange", ax=axes[1])
    axes[1].set_title("Ventas por Categoría", fontsize=13)
    axes[1].set_ylabel("Ventas (USD)")
    axes[1].tick_params(axis="x", rotation=30)
    for i, v in enumerate(ventas_cat):
        axes[1].text(i, v + 150, f"${v:,.0f}", ha="center", fontsize=9)

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

elif menu_actual == "top":
    st.subheader("🏆 Top Productos por Ventas")

    df_top = df_productos.sort_values("Ventas", ascending=False).reset_index(drop=True)
    df_top.index += 1

    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["gold", "silver", "#cd7f32", "steelblue", "steelblue"]
    ax.barh(df_top["Nombre"], df_top["Ventas"], color=colors)
    ax.set_title("Ranking de Productos por Ventas", fontsize=14)
    ax.set_xlabel("Ventas (USD)")
    ax.invert_yaxis()
    for i, v in enumerate(df_top["Ventas"]):
        ax.text(v + 100, i, f"${v:,.0f}", va="center", fontsize=10)

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(df_top[["Nombre", "Categoría", "Ventas", "Antigüedad_meses"]],
                 use_container_width=True)

elif menu_actual == "comparativa":
    st.subheader("👥 Clientes vs Productos")

    col_l, col_r = st.columns(2)

    with col_l:
        st.markdown("**Clientes con mayores ventas**")
        df_c = df_clientes.sort_values("Ventas", ascending=False).head(3)
        st.dataframe(df_c[["Nombre", "Ciudad", "Ventas"]], use_container_width=True, hide_index=True)

    with col_r:
        st.markdown("**Productos con mayores ventas**")
        df_p = df_productos.sort_values("Ventas", ascending=False).head(3)
        st.dataframe(df_p[["Nombre", "Categoría", "Ventas"]], use_container_width=True, hide_index=True)

    st.divider()

    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(df_clientes))
    width = 0.35
    ax.bar(x - width / 2, df_clientes["Ventas"], width, label="Clientes", color="steelblue")
    ax.bar(x + width / 2, df_productos["Ventas"], width, label="Productos", color="darkorange")
    ax.set_xticks(x)
    ax.set_xticklabels([f"#{i+1}" for i in range(len(df_clientes))])
    ax.set_title("Ventas: Clientes vs Productos (por posición)", fontsize=13)
    ax.set_ylabel("Ventas (USD)")
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)
