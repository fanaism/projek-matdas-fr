
import streamlit as st
from solver.solver import solve

import base64
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOGO_PATH = BASE_DIR / "assets" / "logo_linearis.png"


def get_logo_src():
    data = base64.b64encode(LOGO_PATH.read_bytes()).decode()
    return f"data:image/png;base64,{data}"


LOGO_SRC = get_logo_src()


# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="LINEARIS | Penyelesai SPL",
    page_icon="∑",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# MEMUAT CSS
# ==========================================

def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# ==========================================
# NAVIGASI
# ==========================================

def navigate_to(page):
    st.session_state["page"] = page


if "page" not in st.session_state:
    st.session_state["page"] = "Dashboard"


with st.sidebar:

    st.markdown(
        f'<img src="{LOGO_SRC}" style="width:180px; max-width:100%; height:auto;">',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "Navigasi",
        [
            "Dashboard",
            "Penyelesai SPL",
            "Belajar Matematika",
            "Tentang"
        ],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
        <div class="sidebar-footer">
            <span class="status-dot"></span>
            SISTEM AKTIF
            <br><br>
            <small>LINEARIS v1.0.0</small>
            <small>Dibuat dengan Python & Streamlit</small>
        </div>
    """, unsafe_allow_html=True)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown("""
        <div class="section-heading">
            <div>
                <span class="eyebrow">RINGKASAN</span>
                <h2>Ruang Kerja Anda</h2>
            </div>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""<div class="info-card">
<div class="card-number">01</div>
<div class="eyebrow">PERHITUNGAN</div>
<h3>Penyelesai Matriks</h3>
<p>Selesaikan sistem persamaan linear menggunakan metode eliminasi Gauss-Jordan.</p>
<span class="card-tag">METODE NUMERIK ↗</span>
</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""<div class="info-card">
<div class="card-number">02</div>
<div class="eyebrow">EDUKASI</div>
<h3>Belajar Matematika</h3>
<p>Pelajari matriks, elemen pivot, dan operasi baris elementer.</p>
<span class="card-tag">PUSAT PEMBELAJARAN ↗</span>
</div>""", unsafe_allow_html=True)

    with col3:
        st.markdown("""<div class="info-card">
<div class="card-number">03</div>
<div class="eyebrow">ANALISIS</div>
<h3>Analisis Solusi</h3>
<p>Kenali solusi tunggal, solusi tak hingga, dan sistem yang tidak konsisten.</p>
<span class="card-tag">ANALISIS SISTEM ↗</span>
</div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
        <div class="cta-panel">
            <div>
                <span class="eyebrow">SIAP UNTUK MEMULAI?</span>
                <h2>Mari selesaikan persamaan.</h2>
                <p>Mulai eksplorasi sistem persamaan linear Anda.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.button(
        "Buka Penyelesai SPL  ↗",
        type="primary",
        key="dashboard_solver",
        on_click=navigate_to,
        args=("Penyelesai SPL",)
    )


# ==========================================
# PENYELESAI SPL
# ==========================================

elif page == "Penyelesai SPL":

    st.markdown("""
        <span class="eyebrow">RUANG PERHITUNGAN</span>
        <h1 class="page-title">Penyelesai SPL</h1>
        <p class="page-description">
            Atur sistem persamaan, masukkan nilai koefisien,
            dan hitung hasil penyelesaiannya.
        </p>
    """, unsafe_allow_html=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        equations = st.number_input(
            "Jumlah persamaan",
            min_value=1,
            max_value=10,
            value=2,
            key="equation_count"
        )

    with col2:
        variables = st.number_input(
            "Jumlah variabel",
            min_value=1,
            max_value=10,
            value=2,
            key="variable_count"
        )

    st.markdown("### Matriks Augmentasi")

    st.caption(
        "Masukkan nilai koefisien dan konstanta "
        "untuk setiap persamaan."
    )

    matrix = []

    for i in range(int(equations)):

        cols = st.columns(int(variables) + 1)

        row = []

        for j in range(int(variables)):

            value = cols[j].number_input(
                f"x{j + 1}",
                value=0.0,
                key=f"matrix_{i}_{j}",
                format="%.4f"
            )

            row.append(value)

        constant = cols[int(variables)].number_input(
            "Konstanta",
            value=0.0,
            key=f"constant_{i}",
            format="%.4f"
        )

        row.append(constant)
        matrix.append(row)

    st.markdown("""
        <div class="matrix-note">
            <span>ⓘ</span>
            Kolom terakhir menunjukkan nilai konstanta.
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "Hitung Penyelesaian  →",
        type="primary",
        use_container_width=True
    ):

        try:

            result = solve(matrix)

            st.session_state["solver_result"] = result

        except ValueError as error:

            st.error(str(error))

        except Exception as error:

            st.error(f"Perhitungan gagal: {error}")

    result = st.session_state.get("solver_result")

    if result:

        st.divider()

        st.markdown("### Hasil Perhitungan")

        st.info(result["message"])

        st.markdown("#### Bentuk Eselon Baris Tereduksi (RREF)")

        st.dataframe(
            result["rref"],
            use_container_width=True,
            hide_index=True
        )

        if result["type"] == "unique":

            st.markdown("#### Nilai Penyelesaian")

            solution_cols = st.columns(
                len(result["solutions"])
            )

            for i, value in enumerate(result["solutions"]):

                with solution_cols[i]:

                    st.metric(
                        label=f"x{i + 1}",
                        value=f"{value:.6g}"
                    )

        elif result["type"] == "infinite":

            st.warning(
                "Sistem ini memiliki tak hingga banyak penyelesaian."
            )

        else:

            st.error(
                "Sistem ini tidak konsisten "
                "dan tidak memiliki penyelesaian."
            )


# ==========================================
# BELAJAR MATEMATIKA
# ==========================================

elif page == "Belajar Matematika":

    st.markdown("""
        <span class="eyebrow">PUSAT PEMBELAJARAN</span>
        <h1 class="page-title">Belajar Matematika</h1>
        <p class="page-description">
            Pelajari dasar-dasar dan konsep dalam sistem persamaan linear.
        </p>
    """, unsafe_allow_html=True)

    with st.expander("01 — Apa Itu Sistem Persamaan Linear?"):

        st.write("""
        Sistem Persamaan Linear adalah kumpulan persamaan
        yang melibatkan variabel yang sama.

        Tujuannya adalah mencari nilai variabel yang memenuhi
        seluruh persamaan secara bersamaan.
        """)

        st.latex(r"2x + y = 5")

        st.latex(r"x - y = 1")

    with st.expander("02 — Metode Eliminasi Gauss-Jordan"):

        st.write("""
        Eliminasi Gauss-Jordan merupakan metode untuk mengubah
        matriks augmentasi menjadi Bentuk Eselon Baris Tereduksi
        (RREF) menggunakan operasi baris elementer.
        """)

        st.latex(
            r"\left[\begin{array}{cc|c}"
            r"1 & 0 & 2\\"
            r"0 & 1 & 1"
            r"\end{array}\right]"
        )

    with st.expander("03 — Operasi Baris Elementer"):

        st.markdown("""
        - Menukar posisi dua baris.
        - Mengalikan suatu baris dengan konstanta bukan nol.
        - Menambahkan kelipatan suatu baris ke baris lainnya.
        """)


# ==========================================
# TENTANG
# ==========================================

elif page == "Tentang":

    st.markdown("""
        <span class="eyebrow">INFORMASI PROYEK</span>
        <h1 class="page-title">Tentang LINEARIS</h1>
        <p class="page-description">
            Ruang kerja matematika yang dirancang untuk
            mempermudah penyelesaian persamaan linear.
        </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
        <div class="about-card">
            <h2>Tujuan Kami</h2>
            <p>
                LINEARIS merupakan aplikasi interaktif
                yang dirancang untuk menyelesaikan Sistem
                Persamaan Linear (SPL) menggunakan metode
                eliminasi Gauss-Jordan dan Operasi Baris Elementer.
            </p>
            <br>
            <h3>Teknologi yang Digunakan</h3>
            <p>Python · Streamlit · CSS Kustom</p>
            <br>
            <h3>Versi</h3>
            <p>1.0.0 — Pengembangan Awal</p>
        </div>
    """, unsafe_allow_html=True)
