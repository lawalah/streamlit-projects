import streamlit as st

st.title("Lab 2")
st.subheader("Assignment 2 - Streamlit App")
st.text("Adam Zikry (21000893)")


st.sidebar.title("Navigation Menu")
page = st.sidebar.selectbox(
    "Choose a section:",
    ["Home", "Sales", "Customers", "Inventory", "Reports"]
)


if page == "Home":
    st.header("Home")
    st.write("Welcome to the Small Business Dashboard. Use the sidebar to navigate to different sections.")
    if st.button("Show Message"):
        st.success("Welcome! Business overview will be available soon!")

elif page == "Sales":
    st.header("Sales")
    st.write("This is the Sales page. Here you will find information about daily and monthly sales performance.")
    if st.button("Update Sales Data"):
        st.info("Sales data will be updated soon!")

elif page == "Customers":
    st.header("Customers")
    st.write("This section provides insights about your customers and their purchasing behavior.")
    if st.button("Load Customer Info"):
        st.warning("Customer data will be displayed soon!")

elif page == "Inventory":
    st.header("Inventory")
    st.write("This is the Inventory section. Track stock levels, restocks, and supplier information here.")
    if st.button("Check Stock"):
        st.success("Inventory report will be generated soon!")

elif page == "Reports":
    st.header("Reports")
    st.write("View analytical reports summarizing business performance.")
    if st.button("Generate Report"):
        st.info("Reports will be generated soon!")

