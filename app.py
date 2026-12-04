
import streamlit as st
from solver.solver import solve


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LINEARIS | SPL Solver",
    page_icon="∑",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CSS
# ==========================================

def load_css():
    with open("assets/style.css", "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# ==========================================
# NAVIGATION
# ==========================================

def navigate_to(page):
    st.session_state["page"] = page


if "page" not in st.session_state:
    st.session_state["page"] = "Dashboard"


with st.sidebar:

    st.markdown("""
        <div class="sidebar-brand">
            <div class="brand-icon">∑</div>
            <div>
                <h2>LINEARIS</h2>
                <p>MATHEMATICAL WORKSPACE</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown('<p class="menu-label">NAVIGATION</p>',
                unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "SPL Solver",
            "Learn Mathematics",
            "About"
        ],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
        <div class="sidebar-footer">
            <span class="status-dot"></span>
            SYSTEM ONLINE
            <br><br>
            <small>LINEARIS v1.0.0</small>
            <small>Built with Python & Streamlit</small>
        </div>
    """, unsafe_allow_html=True)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":


    st.markdown("""
        <div class="section-heading">
            <div>
                <span class="eyebrow">OVERVIEW</span>
                <h2>Your Workspace</h2>
            </div>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">01</div>
                <span class="card-tag">CALCULATION</span>
                <h3>Matrix Solver</h3>
                <p>
                    Solve systems of linear equations
                    using Gauss-Jordan elimination.
                </p>
                <div class="card-bottom">NUMERICAL METHODS ↗</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">02</div>
                <span class="card-tag">EDUCATION</span>
                <h3>Learn Mathematics</h3>
                <p>
                    Understand matrices, pivots,
                    and elementary row operations.
                </p>
                <div class="card-bottom">LEARNING CENTER ↗</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">03</div>
                <span class="card-tag">ANALYSIS</span>
                <h3>Solution Analysis</h3>
                <p>
                    Discover unique, infinite,
                    and inconsistent solutions.
                </p>
                <div class="card-bottom">SYSTEM ANALYSIS ↗</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
        <div class="cta-panel">
            <div>
                <span class="eyebrow">READY WHEN YOU ARE</span>
                <h2>Let's solve something.</h2>
                <p>Start exploring your system of equations.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    if st.button("Open Solver  ↗", type="primary",
                 key="dashboard_solver"):
        navigate_to("SPL Solver")
        st.rerun()


# ==========================================
# SPL SOLVER
# ==========================================

elif page == "SPL Solver":

    st.markdown("""
        <span class="eyebrow">CALCULATION WORKSPACE</span>
        <h1 class="page-title">SPL Solver</h1>
        <p class="page-description">
            Configure your system, enter coefficients,
            and calculate its solution.
        </p>
    """, unsafe_allow_html=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        equations = st.number_input(
            "Number of equations",
            min_value=1,
            max_value=10,
            value=2,
            key="equation_count"
        )

    with col2:
        variables = st.number_input(
            "Number of variables",
            min_value=1,
            max_value=10,
            value=2,
            key="variable_count"
        )

    st.markdown("### Augmented Matrix")

    st.caption(
        "Enter the coefficient values and constants "
        "for each equation."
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
            "Constant",
            value=0.0,
            key=f"constant_{i}",
            format="%.4f"
        )

        row.append(constant)
        matrix.append(row)

    st.markdown("""
        <div class="matrix-note">
            <span>ⓘ</span>
            Last column represents the constant values.
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "Calculate Solution  →",
        type="primary",
        use_container_width=True
    ):

        try:

            result = solve(matrix)

            st.session_state["solver_result"] = result

        except ValueError as error:

            st.error(str(error))

        except Exception as error:

            st.error(f"Calculation failed: {error}")

    result = st.session_state.get("solver_result")

    if result:

        st.divider()

        st.markdown("### Results")

        st.info(result["message"])

        st.markdown("#### Reduced Row Echelon Form")

        st.dataframe(
            result["rref"],
            use_container_width=True,
            hide_index=True
        )

        if result["type"] == "unique":

            st.markdown("#### Solution Values")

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
                "This system has infinitely many solutions."
            )

        else:

            st.error(
                "This system is inconsistent "
                "and has no solution."
            )


# ==========================================
# LEARN MATHEMATICS
# ==========================================

elif page == "Learn Mathematics":

    st.markdown("""
        <span class="eyebrow">KNOWLEDGE CENTER</span>
        <h1 class="page-title">Learn Mathematics</h1>
        <p class="page-description">
            Explore the foundations behind linear systems.
        </p>
    """, unsafe_allow_html=True)

    with st.expander("01 — What is a System of Linear Equations?"):

        st.write("""
        A system of linear equations is a collection
        of equations involving the same variables.

        The goal is to find values that satisfy
        all equations simultaneously.
        """)

        st.latex(r"2x + y = 5")

        st.latex(r"x - y = 1")

    with st.expander("02 — Gauss-Jordan Elimination"):

        st.write("""
        Gauss-Jordan elimination transforms an augmented
        matrix into Reduced Row Echelon Form (RREF)
        using elementary row operations.
        """)

        st.latex(
            r"\left[\begin{array}{cc|c}"
            r"1 & 0 & 2\\"
            r"0 & 1 & 1"
            r"\end{array}\right]"
        )

    with st.expander("03 — Elementary Row Operations"):

        st.markdown("""
        - Swap two rows.
        - Multiply a row by a nonzero scalar.
        - Add a multiple of one row to another.
        """)


# ==========================================
# ABOUT
# ==========================================

elif page == "About":

    st.markdown("""
        <span class="eyebrow">PROJECT INFORMATION</span>
        <h1 class="page-title">About LINEARIS</h1>
        <p class="page-description">
            A mathematical workspace built to make
            linear equation solving more approachable.
        </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
        <div class="about-card">
            <h2>Our Purpose</h2>
            <p>
                LINEARIS is an interactive application
                designed to solve Systems of Linear
                Equations (SPL) using Gauss-Jordan
                elimination and Elementary Row Operations.
            </p>
            <br>
            <h3>Technology Stack</h3>
            <p>Python · Streamlit · Custom CSS</p>
            <br>
            <h3>Version</h3>
            <p>1.0.0 — Initial Development</p>
        </div>
    """, unsafe_allow_html=True)
