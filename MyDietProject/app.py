import streamlit as st
import pandas as pd
from optimizer import run_de_algorithm, b_df, l_df, d_df, s_df

st.set_page_config(page_title="Evolutionary Diet")
st.title("🥗 Evolutionary Diet Planner")

# User sets targets
st.sidebar.header("Your Daily Targets")
t_cal = st.sidebar.slider("Calories", 1500, 3000, 2000)
t_prot = st.sidebar.slider("Protein (g)", 50, 200, 100)

if st.button("Generate Best Diet"):
    best_idx, history = run_de_algorithm(t_cal, t_prot)
    
    # Show results
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Your Meal Plan")
        st.write(f"🍳 **Breakfast:** {b_df.iloc[best_idx[0]]['Name']}")
        st.write(f"🥗 **Lunch:** {l_df.iloc[best_idx[1]]['Name']}")
        st.write(f"🍲 **Dinner:** {d_df.iloc[best_idx[2]]['Name']}")
        st.write(f"🍎 **Snack:** {s_df.iloc[best_idx[3]]['Name']}")
    
    with col2:
        st.subheader("Algorithm Performance")
        st.line_chart(history) # This is the Convergence Curve!