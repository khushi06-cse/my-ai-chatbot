import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

# .env file se environment variables load karo
load_dotenv()

# Streamlit Page Configuration
st.set_page_config(page_title="My AI Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 My Personal AI Chatbot")
st.caption("Powered by Gemini & Streamlit")

# API Key check karna
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("Error: GEMINI_API_KEY nahi mili. Please check your .env file.")
    st.stop()

# Gemini Client Initialize karna
client = genai.Client(api_key=api_key)

# Chat history ko session state me store karna taaki refresh par delete na ho
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Main aapki kya madad kar sakta hoon?"}
    ]

# Purani chat history ko screen par display karna
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input lena
if user_input := st.chat_input("Yahan kuch bhi type karein..."):
    
    # User ka message screen par dikhana aur history me add karna
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Bot ka response generate karna
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        response_placeholder.markdown("*Thinking...*")
        
        try:
            # Gemini Model ko call karna
            response = client.models.generate_content(
                model='gemini-2.5-flash', # Sabse latest aur fast model
                contents=user_input
            )
            
            bot_response = response.text
            response_placeholder.markdown(bot_response)
            
            # Bot ka response history me add karna
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
            
        except Exception as e:
            response_placeholder.markdown(f"❌ Error aaya: {str(e)}")