# 🌍 Global Earthquake Monitoring

<p align="center">
  **End-to-End API Data Pipeline & Interactive Dashboard**
  <br/>
  Monitoring dan visualisasi data gempa bumi global menggunakan USGS API, PySpark, Supabase PostgreSQL, dan Streamlit.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" />
  <img src="https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
</p>

<p align="center">
  <a href="https://earthquake-app-irsyad-dong.streamlit.app/">
    <strong>🚀 Open Live Dashboard</strong>
  </a>
  &nbsp; • &nbsp;
  <a href="https://github.com/OnuZoo/earthquake-streamlit-dashboard">
    <strong>📂 GitHub Repository</strong>
  </a>
</p>

---

## 📌 About The Project

**Global Earthquake Monitoring** adalah proyek Data Engineering yang dirancang untuk mengambil, mengolah, menyimpan, dan memvisualisasikan data gempa bumi global menggunakan teknologi berbasis cloud.

Proyek ini menggunakan data dari **USGS Earthquake API** sebagai sumber data utama. Data yang diperoleh kemudian diproses menggunakan PySpark untuk melakukan data cleaning, transformasi, kategorisasi, dan agregasi.

Data hasil pengolahan disimpan ke dalam Supabase PostgreSQL dan ditampilkan melalui dashboard interaktif menggunakan Streamlit Community Cloud.

Proyek ini menerapkan arsitektur **End-to-End ETL (Extract, Transform, Load)** dengan pendekatan API-based micro-batch pipeline.

## 🎯 Project Objectives

- Mengimplementasikan proses ETL menggunakan REST API.
- Mengolah dan membersihkan data menggunakan PySpark.
- Menerapkan explicit schema dan data type normalization.
- Mengklasifikasikan gempa berdasarkan magnitudo dan kedalaman.
- Menyimpan data ke cloud database menggunakan PostgreSQL.
- Membangun dashboard interaktif untuk eksplorasi data gempa.

## 🏗️ System Architecture

Pipeline terdiri dari empat komponen utama:

```text
       ┌─────────────────────────┐
       │       USGS API          │
       │   Earthquake GeoJSON    │
       └────────────┬────────────┘
                    │
                    ▼
       ┌─────────────────────────┐
       │      EXTRACT            │
       │     Google Colab        │
       │  REST API & JSON        │
       └────────────┬────────────┘
                    │
                    ▼
       ┌─────────────────────────┐
       │      TRANSFORM          │
       │        PySpark          │
       │  Cleaning & Aggregation │
       └────────────┬────────────┘
                    │
                    ▼
       ┌─────────────────────────┐
       │        LOAD             │
       │  Supabase PostgreSQL    │
       │   Cloud Database        │
       └────────────┬────────────┘
                    │
                    ▼
       ┌─────────────────────────┐
       │     VISUALIZATION       │
       │       Streamlit         │
       │ Interactive Dashboard  │
       └─────────────────────────┘
```

### Pipeline Workflow

| Stage | Technology | Description |
|---|---|---|
| Extract | USGS REST API | Mengambil data gempa dalam format GeoJSON. |
| Transform | PySpark | Cleaning, filtering, categorization, dan aggregation. |
| Load | Supabase PostgreSQL | Menyimpan data hasil transformasi. |
| Visualization | Streamlit | Menampilkan dashboard interaktif secara online. |

**Pipeline execution:** Data diambil melalui proses micro-batch on-demand. Pipeline dapat dijalankan kembali untuk mengambil snapshot data terbaru dan memperbarui database tanpa menduplikasi event ID.

## ✨ Dashboard Features

### 1. Earthquake Statistics

Menampilkan informasi statistik gempa berdasarkan data yang tersimpan:

- Total Events
- Average Magnitude
- Maximum Magnitude
- Tsunami Alerts

### 2. Magnitude Category

Mengelompokkan event gempa berdasarkan magnit
