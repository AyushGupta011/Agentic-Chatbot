import streamlit as st

from src.langgraph.ui.streamlitui.loadui import LoadUI
from src.langgraph.LLM.Groqllm import GroqLLM
from src.langgraph.graph.graphBulder import GraphBuilder
from src.langgraph.ui.streamlitui.displayResult import DisplayResult

def load_langgraph_agentic_ui():

    """Main function to load the Streamlit UI for AGENTIC-AI :CHATBOT.
    This function initializes the LoadUI class and calls the method to load the Streamlit UI.
    """


    ## load the UI
    ui_loader = LoadUI()
    user_input=ui_loader.load_streamlit_ui()
    if not user_input:
        st.error("Error:Failed to load user input from the UI.")
        return
    user_message=st.chat_input("Type your mission brief...")

    if user_message:
        try:
            ## configure LLM
            obj_llm_config=GroqLLM(user_contols_input=user_input)
            model=obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: Failed to initialize the LLM model.")
                return
            
            # initialize and set up the graph based on the usecase
            usecase=user_input.get("usecase_choice")

            if not usecase:
                st.error("Error: Use case not selected.")
                return
            
            # Build the graph based on the selected use case

            graph_builder=GraphBuilder(model)
            try:
                graph=graph_builder.setup_graph(usecase)
                DisplayResult(usecase,graph,user_message).display_chatbot_response()
            except ValueError as e:
                st.error(f"Error setting up the graph: {str(e)}")
                return



        except Exception as e:
            st.error(f"Error: An unexpected error occurred - {str(e)}")
            return