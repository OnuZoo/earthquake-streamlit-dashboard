from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Konfigurasi Halaman Streamlit
st.set_page_config(
    page_title="Earthquake Monitoring", page_icon="🌍", layout="wide"
)

st.title("🌍 Global Earthquake Monitoring Dashboard")
st.caption(
    "Pipeline: USGS API → PySpark (Google Colab) → Supabase PostgreSQL "
    "→ Streamlit Cloud"
)


# 2. Koneksi Database & Fungsi Data Loader (Cached)
@st.cache_resource
def get_engine():
    """Membuat SQLAlchemy Engine dari Streamlit Secrets."""
    cfg = st.secrets["database"]
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=cfg["user"],
        password=cfg["password"],
        host=cfg["host"],
        port=int(cfg["port"]),
        database=cfg["dbname"],
        query={"sslmode": "require"},
    )
    return create_engine(url, pool_pre_ping=True)


@st.cache_data(ttl=60)
def load_data():
    """Mengambil data clean dan summary dari Supabase DB."""
    engine = get_engine()
    with engine.connect() as conn:
        df_clean = pd.read_sql(
            text(
                "SELECT * FROM public.earthquakes_clean "
                "ORDER BY event_time DESC"
            ),
            conn,
        )
        df_summary = pd.read_sql(
            text(
                "SELECT * FROM public.earthquakes_summary "
                "ORDER BY total_events DESC"
            ),
            conn,
        )
    return df_clean, df_summary


# 3. Load Data Awal (Inisialisasi Data Pertama Kali)
df_clean, df_summary = load_data()

# Tombol interaksi untuk membersihkan cache & refresh data
if st.button("🔄 Refresh Data from Supabase"):
    st.cache_data.clear()
    df_clean, df_summary = load_data()
    st.rerun()


# 4. Fitur Interaktif pada Sidebar Filter
st.sidebar.header("Filter Data")
min_mag = st.sidebar.slider("Minimum Magnitude", 0.0, 8.0, 2.0, 0.5)
search_place = st.sidebar.text_input("Search Location (e.g., Alaska, Japan)")

# Logika Filter DataFrame Pandas
filtered = df_clean[df_clean["magnitude"] >= min_mag].copy()
if search_place:
    filtered = filtered[
        filtered["place"].str.contains(search_place, case=False, na=False)
    ]


# 5. Tampilan Panel Utama: Metrik KPI
c1, c2, c3, c4 = st.columns(4)

total_events = len(filtered)
avg_mag = filtered["magnitude"].mean() if total_events > 0 else 0.00
max_mag = filtered["magnitude"].max() if total_events > 0 else 0.00
tsunami_alerts = (
    int(filtered["tsunami"].fillna(0).sum()) if total_events > 0 else 0
)

c1.metric("Total Events", total_events)
c2.metric("Average Magnitude", f"{avg_mag:.2f}")
c3.metric("Max Magnitude", f"{max_mag:.2f}")
c4.metric("Tsunami Alerts", tsunami_alerts)


# 6. Tampilan Panel Utama: Grafik Ringkasan & Peta Sebaran
col_left, col_right = st.columns([1, 1.3])

with col_left:
    st.subheader("Events by Magnitude Category")
    fig_bar = px.bar(
        df_summary,
        x="magnitude_category",
        y="total_events",
        color="magnitude_category",
        text="total_events",
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_right:
    st.subheader("Earthquake Epicenter Map")
    if total_events > 0:
        map_df = filtered.rename(columns={"latitude": "lat", "longitude": "lon"})
        st.map(map_df)
    else:
        st.info("No data available for the map based on current filters.")


# 7. Tampilan Panel Utama: Tabel Detail Data Terfilter
st.subheader("Cleaned Earthquake Records")
st.dataframe(filtered, use_container_width=True)
