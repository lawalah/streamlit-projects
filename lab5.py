import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
import plotly.express as px
from pandas.plotting import parallel_coordinates

# load dataset
df = pd.read_csv("tips.csv")
st.write(df.head(5))

st.title("Examples of Advanced Data Visualization")

# example 1
with st.expander("Mosai Plot (Marimekko)"):
    st.write("A **Mosaic Plot**")
    fig_mekko = px.histogram(df, x="day", y="total_bill", color="sex", barmode="stack", histfunc="sum", height=500)
    fig_mekko.update_layout(yaxis_title="Total Bill")
    st.plotly_chart(fig_mekko)

# example 2
with st.expander("Trellis Display"):
    st.write("A **Trellis Display**")
    # create a Trellis Display using Altair
    trellis_chart = alt.Chart(df).mark_point().encode(
        x='total_bill',
        y='tip',
        color='sex',
        facet=alt.Facet('day:N', columns=1)
    )
    st.altair_chart(trellis_chart, use_container_width=True)

# example 3
with st.expander("Heatmap"):
    st.write("A **Heatmap Visualization**")
    pivot_table = pd.pivot_table(df, values='total_bill', index='day', columns='time', aggfunc='mean')
    fig, ax=plt.subplots()
    sns.heatmap(pivot_table, annot=True, cmap='YlGnBu', ax=ax)
    st.pyplot(fig)

# example 4
with st.expander("Multivariate Scatter Plot"):
    st.write("A **Multivariate Scatter Plot**")
    scatter_plot = alt.Chart(df).mark_circle(size=60).encode(
        x='total_bill',
        y='tip',
        color='sex',
        size='size',
        tooltip=['total_bill', 'tip', 'sex', 'size', 'smoker']
    ).interactive()
    st.altair_chart(scatter_plot, use_container_width=True)

# example 5
with st.expander("Parallel Coordinate Plot"):
    st.write("A **Parallel Coordinate Plot**")
    fig, ax = plt.subplots(figsize=(10, 6))
    parallel_coordinates(df[['total_bill', 'tip', 'size', 'day']], 'day', ax=ax, color=('black', 'green', 'yellow', 'blue'))
    st.pyplot(fig)

# example 6
with st.expander("Grand Tour (3D Scatter Plot)"):
    st.write("A **3D Scatter Plot**")
    fig_3d = px.scatter_3d(df, x='total_bill', y='tip', z='size')
    st.plotly_chart(fig_3d)
    