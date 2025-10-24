import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.sidebar.title("Navigation Menu")
page = st.sidebar.selectbox(
    "Choose a section:",
    ["Home", "Coffee Sales"]
)


if page == "Home":
    st.header("Home")
    st.write("Welcome to the International Coffee Garden Dashboard.")
    #if st.button("Display Image"):
    st.image("https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fi.pinimg.com%2F736x%2F59%2F9e%2F9a%2F599e9a61e2e7e98ed227a1365653f023.jpg&f=1&nofb=1&ipt=29a6d389edc5f8a9228e31b830a7538fe2f20fc45f517cbff7a97b268230a2dc")

elif page == "Coffee Sales":
    st.header("Sales")
    st.write("This is the Coffee Sales page. Here you will find information about sales performances.")
    #if st.button("Display Sales Data"):
        #st.info("Sales Data:")

# load dataset
    data = {
        'Coffee Type':['Malaysiano', 'Espresso', 'Indiano', 'Mochano', 'Cappacuno', 'Latte'],
        'Sales':[300, 500, 100, 900, 72, 1827],
    }

    df = pd.DataFrame(data)
    best_sale = df[df['Sales'] == df['Sales'].max()]
    worst_sale = df[df['Sales'] == df['Sales'].min()]

    monthly_sales = {
            'Month': ['January', 'February', 'March', 'April', 'June'],
            'Sales': [3000, 2500, 3800, 3850, 4100]
        }

    month_df = pd.DataFrame(monthly_sales)

    print (best_sale)
    print (worst_sale)

    st.title("International Coffee Garden")
    st.subheader("Bar chart for coffee sales")
    fig, ax = plt.subplots()
    ax.bar(df['Coffee Type'], df['Sales'])
    ax.bar(best_sale['Coffee Type'], best_sale['Sales'], label="Best Sales", color='green')
    ax.bar(worst_sale['Coffee Type'], worst_sale['Sales'], label="Worst Sales", color='red')
    ax.legend()
    # push to streamlit
    st.pyplot(fig)

    st.subheader("Pie chart for coffee sales")

    fig3, ax3 = plt.subplots()
    colors = ['red', 'blue', 'green', 'orange', 'purple', 'yellow']
    ax3.pie(df['Sales'], labels=df['Coffee Type'], autopct='%1.1f%%', startangle=140, colors=colors)
    ax3.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    st.pyplot(fig3)

    #st.write("Best selling coffee is " + best_sale['Coffee Type'].values[0] + " with sales of " + str(best_sale['Sales'].values[0]))
    st.write("Best selling coffee:")
    st.write(best_sale)
    st.write("Worst selling coffee:")
    st.write(worst_sale)

    st.subheader("Line chart for monthly sales")
    fig4, ax4 = plt.subplots()
    ax4.plot(month_df['Month'], month_df['Sales'], marker='o', linestyle='-', color='blue')
    ax4.set_xlabel('Month')
    ax4.set_ylabel('Sales (RM)')
    ax4.set_title("Monthly Sales Performance Jan–Jun (except May)")
    ax4.grid(True)
    st.pyplot(fig4)