import streamlit as st
import xmlrpc.client

st.title("🌦 Distributed Weather Info System (RMI Style)")

server_url = st.text_input("Enter XML-RPC Server URL", "http://localhost:8000")
city = st.text_input("Enter City Name", "Mumbai")

if st.button("Get Weather"):
    try:
        proxy = xmlrpc.client.ServerProxy(server_url)
        result = proxy.get_weather(city)
        st.success(result)
    except Exception as e:
        st.error(f"Error connecting to server: {e}")

st.caption("💡 Demonstrates Distributed Cloud Computing using XML-RPC + Streamlit")
