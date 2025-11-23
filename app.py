import streamlit as st
# import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("CP9")

st.text("Choose a function")
# selectbox for functions
function = st.selectbox("Functions", ["y = x^2", "y = |x|", "y = x", "y = sen(x)"])
# slider for range of values
range = st.slider("Range of values", 0, 100, 10)

if st.button("Generate Graphic"):
    x = np.linspace(-range, range, 100)
    if function == "y = x^2":
        y = x**2
    elif function == "y = |x|":
        y = np.abs(x)
    elif function == "y = x":
        y = x
    elif function == "y = sen(x)":
        y = np.sin(x)

    # df = pd.DataFrame({function: y}, index=x)
    # st.line_chart(df)

    fig, ax = plt.subplots()
    ax.plot(x, y, color = "blue" , linewidth=2)
    ax.set_title(f"{function}")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True)
    
    st.pyplot(fig)
