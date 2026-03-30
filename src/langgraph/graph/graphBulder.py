from langgraph.graph import StateGraph,START,END
from src.langgraph.state.state import State
from src.langgraph.nodes.basicChatbot import BasicChatbotNode


class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)

    def basic_chatbot_build_graph(self):
        """
        Builds a basic chatbot graph using langgraph
        This method initializes a chatbot node using the `BasicChatbotNode` class
        and integrates it into the graph . The chatbot node is set as both the entry and exit point of the graph.
        """
        self.basic_chatbot=BasicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)
        
        ## setup define which function to call based on the usecase
    def setup_graph(self,usecase):
        """
        Sets up the graph based on the selected use case.

        """
        if usecase=="Basic Chatbot":
            self.basic_chatbot_build_graph()
        return self.graph_builder.compile()
        