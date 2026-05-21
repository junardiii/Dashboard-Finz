import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="FinZ Financial Analytics Dashboard",
    page_icon="💰",
    layout="wide"
)

# ==================================================
# PATH PROJECT
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    csv_path = BASE_DIR / "data" / "dataset_finz.csv"

    df = pd.read_csv(csv_path)

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    return df


df = load_data()

# ==================================================
# TITLE
# ==================================================

st.title("💰 FinZ Financial Analytics Dashboard")

st.markdown("""
Dashboard analisis transaksi pengguna Gen-Z untuk:

- Analisis pola pengeluaran
- Prediksi saldo akhir bulan
- Deteksi over-spending
- Evaluasi performa machine learning
- Analisis feature importance
""")

st.divider()

# ==================================================
# SIDEBAR FILTER
# ==================================================

st.sidebar.header("Filter Dashboard")

kategori_filter = st.sidebar.multiselect(
    "Pilih Kategori",
    options=sorted(df["kategori"].unique()),
    default=sorted(df["kategori"].unique())
)

df_filtered = df[
    df["kategori"].isin(kategori_filter)
]

if len(df_filtered) == 0:
    st.warning(
        "Tidak ada data yang sesuai dengan filter."
    )
    st.stop()

# ==================================================
# KPI
# ==================================================

st.header("📊 Ringkasan Dataset")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Jumlah Transaksi",
        f"{len(df_filtered):,}"
    )

with col2:
    st.metric(
        "Jumlah Pengguna",
        f"{df_filtered['id_pengguna'].nunique():,}"
    )

with col3:
    st.metric(
        "Total Pengeluaran",
        f"Rp {df_filtered['jumlah_pengeluaran'].sum():,.0f}"
    )

with col4:
    st.metric(
        "Total Deposit",
        f"Rp {df_filtered['uang_masuk_deposit'].sum():,.0f}"
    )

st.divider()

# ==================================================
# BUSINESS QUESTION 1
# ==================================================

st.header("📈 Total Pengeluaran per Kategori")

pengeluaran_kategori = (
    df_filtered
    .groupby("kategori")["jumlah_pengeluaran"]
    .sum()
    .sort_values(ascending=False)
)

kategori_terbesar = pengeluaran_kategori.idxmax()

fig, ax = plt.subplots(figsize=(10,5))

pengeluaran_kategori.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Total Pengeluaran per Kategori")
ax.set_xlabel("Kategori")
ax.set_ylabel("Total Pengeluaran (Rp)")

plt.xticks(rotation=45)

st.pyplot(fig)

st.info(
    f"Kategori dengan total pengeluaran terbesar adalah **{kategori_terbesar}**."
)

st.divider()

# ==================================================
# BUSINESS QUESTION 4
# ==================================================

st.header("📉 Tren Pengeluaran Harian")

daily_spending = (
    df_filtered
    .groupby(df_filtered["timestamp"].dt.date)
    ["jumlah_pengeluaran"]
    .sum()
)

fig, ax = plt.subplots(figsize=(12,5))

daily_spending.plot(
    ax=ax
)

ax.set_title("Tren Pengeluaran Harian")
ax.set_xlabel("Tanggal")
ax.set_ylabel("Total Pengeluaran (Rp)")

st.pyplot(fig)

st.divider()

# ==================================================
# OVERSPENDING
# ==================================================

st.header("⚠️ Deteksi Over-Spending")

fig, ax = plt.subplots(figsize=(10,4))

sns.boxplot(
    x=df_filtered["jumlah_pengeluaran"],
    ax=ax
)

ax.set_title(
    "Distribusi Pengeluaran"
)

st.pyplot(fig)

Q1 = df_filtered["jumlah_pengeluaran"].quantile(0.25)
Q3 = df_filtered["jumlah_pengeluaran"].quantile(0.75)

IQR = Q3 - Q1

upper_bound = Q3 + 1.5 * IQR

over_spending_count = (
    df_filtered["jumlah_pengeluaran"] > upper_bound
).sum()

st.warning(
    f"Ditemukan **{over_spending_count} transaksi** yang termasuk kategori over-spending."
)

st.divider()

# ==================================================
# BUSINESS QUESTION 2
# ==================================================

st.header("🤖 Evaluasi Model Machine Learning")

try:

    evaluasi = pd.read_csv(
        BASE_DIR / "models" / "evaluasi_model.csv"
    )

    mae = evaluasi.loc[0, "Value"]
    rmse = evaluasi.loc[1, "Value"]
    r2 = evaluasi.loc[2, "Value"]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "MAE",
            f"{mae:,.0f}"
        )

    with col2:
        st.metric(
            "RMSE",
            f"{rmse:,.0f}"
        )

    with col3:
        st.metric(
            "R² Score",
            f"{r2:.4f}"
        )

    if r2 > 0.7:
        st.success(
            "Model memiliki performa prediksi yang baik."
        )
    elif r2 > 0:
        st.info(
            "Model memiliki performa prediksi yang cukup baik."
        )
    else:
        st.warning(
            "Model masih perlu ditingkatkan karena nilai R² belum optimal."
        )

except Exception as e:

    st.warning(
        f"evaluasi_model.csv tidak ditemukan ({e})"
    )

st.divider()

# ==================================================
# ACTUAL VS PREDICTED
# ==================================================

st.header("🎯 Actual vs Predicted Balance")

try:

    prediksi = pd.read_csv(
        BASE_DIR / "models" / "hasil_prediksi.csv"
    )

    fig, ax = plt.subplots(figsize=(8,6))

    ax.scatter(
        prediksi["saldo_aktual"],
        prediksi["saldo_prediksi"],
        alpha=0.5
    )

    ax.set_xlabel("Saldo Aktual")
    ax.set_ylabel("Saldo Prediksi")

    ax.set_title(
        "Perbandingan Saldo Aktual dan Prediksi"
    )

    st.pyplot(fig)

except Exception as e:

    st.warning(
        f"hasil_prediksi.csv tidak ditemukan ({e})"
    )

st.divider()

# ==================================================
# BUSINESS QUESTION 3
# ==================================================

st.header("⭐ Top Feature Importance")

fitur_utama = "Belum tersedia"

try:

    importance = pd.read_csv(
        BASE_DIR / "models" / "feature_importance.csv"
    )

    fig, ax = plt.subplots(figsize=(10,6))

    sns.barplot(
        data=importance.head(10),
        x="Importance",
        y="Feature",
        ax=ax
    )

    ax.set_title(
        "Top 10 Feature Importance"
    )

    st.pyplot(fig)

    fitur_utama = (
        importance.iloc[0]["Feature"]
    )

    st.success(
        f"Feature paling berpengaruh terhadap prediksi saldo adalah **{fitur_utama}**."
    )

    st.subheader(
        "Detail Feature Importance"
    )

    st.dataframe(
        importance.head(10),
        use_container_width=True
    )

except Exception as e:

    st.warning(
        f"feature_importance.csv tidak ditemukan ({e})"
    )

st.divider()

# ==================================================
# DISTRIBUSI SALDO
# ==================================================

st.header("💳 Distribusi Saldo Pengguna")

fig, ax = plt.subplots(figsize=(10,5))

sns.histplot(
    df_filtered["saldo_bank"],
    bins=30,
    kde=True,
    ax=ax
)

ax.set_title(
    "Distribusi Saldo Bank"
)

ax.set_xlabel(
    "Saldo Bank"
)

st.pyplot(fig)

st.divider()

# ==================================================
# DATASET PREVIEW
# ==================================================

st.header("📋 Preview Dataset")

st.dataframe(
    df_filtered.head(20),
    use_container_width=True
)

st.divider()

# ==================================================
# KESIMPULAN
# ==================================================

st.header("📝 Kesimpulan")

st.markdown(f"""
### Temuan Utama

1. Kategori dengan pengeluaran terbesar adalah **{kategori_terbesar}**.
2. Terdapat **{over_spending_count} transaksi** yang terindikasi over-spending.
3. Feature paling berpengaruh terhadap prediksi saldo adalah **{fitur_utama}**.
4. Model machine learning digunakan untuk memprediksi saldo akhir bulan berdasarkan histori transaksi pengguna.

Dashboard ini membantu pengguna memahami pola pengeluaran, memonitor kondisi keuangan, dan mendeteksi potensi over-spending lebih awal.
""")