import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Sigmoid Activation Function")

x = np.linspace(-5, 5, 200)
sigmoid = 1 / (1 + np.exp(-x))

plt.figure()
plt.plot(x, sigmoid)
plt.xlabel("Input")
plt.ylabel("Output")
plt.title("Sigmoid Function")
plt.grid(True)

st.pyplot(plt)
