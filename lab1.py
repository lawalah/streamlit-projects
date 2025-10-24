import streamlit as st

st.title('Data Visualization Lab 1')
st.header('21000893')
st.subheader("Adam Zikry")
st.text("powered by Streamlit")

_ = """st.markdown("""
# This is Heading 1 <br/> i don't care
#<h1> I do care </h1>

""", True)

st.markdown("""
# Markdown Example
## This is a second-level heading
### This is a third-level heading
#### This is a fourth-level heading
##### This is a fifth-level heading
###### This is a sixth-level heading
#<h1><b>This is an HTML heading</b></h1>

#AddEmoji
            #<b>:sad:</b>
                #:smile:
           # bold
""", True)

"""

#st.write(st)
st.header("anyways.... here's Pochita!")
st.video("https://www.youtube.com/watch?v=Vgt8lgP-c1c")

st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose Page", ["Introduction", "Visual Picture", "Visual Graph", "Interactive Graph"])

if page =="Introduction":
	st.title("This is a Data Visualization Module")
	st.write("Use the menu to explore different visualization options")

elif page == ("Visual Picture"):
	st.title("Visual Picture")
	st.markdown(""" # I hope you understand the difference""")
else:
	st.title("Do not be left behind")

if page == "Visual Picture":
    st.title("")
    if st.button("Display Image"):
        st.image("https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fwegotthiscovered.com%2Fwp-content%2Fuploads%2F2022%2F10%2Fpochita-chainsaw-man.jpg&f=1&nofb=1&ipt=83bdadad334c1d715158f2a74c77139467e1d935f73f5cf0255d0cfa79d23ece", caption="Pochita", use_container_width=True)

if page == "Visual Graph":
    st.title("Visual Graph Sample")
    st.image("https://external-content.duckduckgo.com/iu/?u=http%3A%2F%2Fintellspot.com%2Fwp-content%2Fuploads%2F2017%2F12%2Fbar-chart-example.png&f=1&nofb=1&ipt=323b0bc781578d43bc10567fa5a2875317cd22510dbaccc32c4dae320a10bc37")

import matplotlib.pyplot as plt
if page == ("Interactive Graph"):
    st.title("Visualization")
    if st.button("Show Bar"):
        data={"Raspberry":10, "Blueberry":20, "Strawberry":30}
        fig, ax = plt.subplots()
        ax.bar(data.keys(), data.values(), color="skyblue")
        st.pyplot(fig)