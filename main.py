from google import genai
import streamlit as st
st.tittle("Ayan chatbot")

client = genai.Client(api_key="AQ.Ab8RN6LrfG_hR1iIIR7riCJhx1Egao9ryICYmUEnBZt1Is2G-w")
userinput=st.text_input("Enter your message") 


if st.button("Send"):
    interaction = client.interactions.create(
        model="gemini-3.7-flash",
        input=userinput
    )

    st.markdown(interaction.output_text)
