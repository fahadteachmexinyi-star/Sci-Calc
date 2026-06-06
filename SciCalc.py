import streamlit as st
import numpy as np
import statistics as stats
from scipy import stats as scipy_stats
import math

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Scientific Calculator",
    page_icon="🧮",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

.title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#00D4FF;
    margin-bottom:20px;
}

.card {
    background-color:#1E1E1E;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 15px rgba(0,212,255,0.3);
}

.result {
    background-color:#00D4FF;
    color:black;
    padding:15px;
    border-radius:10px;
    font-size:22px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🧮 Scientific Calculator Pro</div>',
            unsafe_allow_html=True)

tab1, tab2 = st.tabs(["Scientific Calculator", "Statistics Calculator"])

# =====================================================
# SCIENTIFIC CALCULATOR
# =====================================================
with tab1:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("Scientific Expression")

    expression = st.text_input(
        "Enter Expression",
        placeholder="Example: sin(30) + sqrt(25) + log10(100)"
    )

    allowed = {
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "sqrt": math.sqrt,
        "log": math.log,
        "log10": math.log10,
        "pi": math.pi,
        "e": math.e,
        "pow": pow,
        "abs": abs
    }

    if st.button("Calculate"):
        try:
            result = eval(expression, {"__builtins__": None}, allowed)

            st.markdown(
                f'<div class="result">Result = {result}</div>',
                unsafe_allow_html=True
            )

        except Exception as e:
            st.error(f"Error: {e}")

    st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# STATISTICS CALCULATOR
# =====================================================
with tab2:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("Statistical Analysis")

    data_input = st.text_area(
        "Enter numbers separated by commas",
        placeholder="10,20,30,40,50"
    )

    if st.button("Analyze Data"):

        try:
            numbers = [float(x.strip())
                       for x in data_input.split(",") if x.strip()]

            mean_val = np.mean(numbers)
            median_val = np.median(numbers)

            try:
                mode_val = stats.mode(numbers)
            except:
                mode_val = "No unique mode"

            std_val = np.std(numbers)
            var_val = np.var(numbers)

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Mean", round(mean_val, 4))
                st.metric("Median", round(median_val, 4))
                st.metric("Mode", str(mode_val))
                st.metric("Minimum", min(numbers))

            with col2:
                st.metric("Maximum", max(numbers))
                st.metric("Sum", round(sum(numbers), 4))
                st.metric("Std Dev", round(std_val, 4))
                st.metric("Variance", round(var_val, 4))

        except Exception as e:
            st.error(f"Invalid Input: {e}")

    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("Built with Streamlit • Scientific + Statistics Calculator")
