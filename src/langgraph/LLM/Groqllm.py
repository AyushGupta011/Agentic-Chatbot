import os
import streamlit as st

from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self,user_contols_input):
        self.user_controls_input=user_contols_input
    
    def get_llm_model(self):
            try:
                groq_api_key=self.user_controls_input["GROQ_API_KEY"]
                selected_groq_model=self.user_controls_input["GROQ_MODEL_OPTIONS"]
                if groq_api_key=='' and os.environ["GROQ_API_KEY"]=='':
                    st.error("Groq API Key is missing. Please set it in the environment variables or enter it in the UI.")

                llm=ChatGroq(model=selected_groq_model, api_key=groq_api_key)
            except Exception as e:
                raise ValueError(f"Error initializing Groq LLM: {str(e)}")
            return llm

