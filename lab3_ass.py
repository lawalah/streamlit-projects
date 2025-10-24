import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.sidebar.title("Navigation Menu")
page = st.sidebar.selectbox(
    "Choose a section:",
    ["Home", "Tea Sales"]
)

if page == "Home":
    st.header("Home")
    st.write("Welcome to the International Tea Garden Dashboard.")
    st.image("https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Flirp.cdn-website.com%2F17f4972a%2Fdms3rep%2Fmulti%2Fopt%2Ftea-garden-social-image-1920w.png&f=1&nofb=1&ipt=ea6126137802b8e8fb19d7eb7251452da10ced1e81e0d25af14cdd0ff0ffa5a6")

elif page == "Tea Sales":
    st.header("Sales")
    st.write("This is the Tea Sales page. Here you will find information about tea sales performances.")

    data = {
        'Tea Type': ['Camelia Oolong', 'Jasmine Green', 'Da Hong Pao', 'Tie Guan Yin', 'Yunnan Puer'],
        'Sales': [420, 780, 350, 250, 890],
    }

    df = pd.DataFrame(data)

    # slider
    min_sales = st.slider("Filter teas with minimum sales (RM)",
                          min_value=int(df['Sales'].min()),
                          max_value=int(df['Sales'].max()),
                          value=int(df['Sales'].min()))

    filtered_df = df[df['Sales'] >= min_sales]

    best_sale = filtered_df[filtered_df['Sales'] == filtered_df['Sales'].max()]
    worst_sale = filtered_df[filtered_df['Sales'] == filtered_df['Sales'].min()]

    st.write("Filtered Data:")
    st.dataframe(filtered_df)

    # bar chart
    st.subheader("Bar chart for tea sales")
    fig, ax = plt.subplots()
    ax.bar(filtered_df['Tea Type'], filtered_df['Sales'], color='teal')
    ax.bar(best_sale['Tea Type'], best_sale['Sales'], label="Best Sales", color='green')
    ax.bar(worst_sale['Tea Type'], worst_sale['Sales'], label="Worst Sales", color='red')
    ax.set_xlabel("Tea Type")
    ax.set_ylabel("Sales (RM)")
    ax.legend()
    st.pyplot(fig)

    # pie chart
    st.subheader("Pie chart for tea sales")
    fig2, ax2 = plt.subplots()
    colors = plt.cm.Paired.colors[:len(filtered_df)]
    ax2.pie(filtered_df['Sales'], labels=filtered_df['Tea Type'], autopct='%1.1f%%', startangle=140, colors=colors)
    ax2.axis('equal')
    st.pyplot(fig2)

    # line chart
    monthly_sales = {
        'Month': ['January', 'February', 'March', 'April', 'June'],
        'Sales': [3100, 2700, 3500, 4000, 4300]
    }
    month_df = pd.DataFrame(monthly_sales)

    st.subheader("Line chart for monthly sales")
    fig3, ax3 = plt.subplots()
    ax3.plot(month_df['Month'], month_df['Sales'], marker='o', linestyle='-', color='purple')
    ax3.set_xlabel('Month')
    ax3.set_ylabel('Sales (RM)')
    ax3.set_title("Monthly Tea Sales Performance Jan–Jun (except May)")
    ax3.grid(True)
    st.pyplot(fig3)

    # sum up
    st.write("Best selling tea:")
    st.write(best_sale)
    st.write("Worst selling tea:")
    st.write(worst_sale)