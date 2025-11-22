import streamlit as st
# import pandas as pd
# import numpy as np

st.title("CP9")

st.text("Choose a function")
# selectbox for functions
selection = st.selectbox("Functions", ["y = x^2", "y = |x|", "y = x"])
# slider for range of values
range = st.slider("Range of values", 0, 100, 10)

