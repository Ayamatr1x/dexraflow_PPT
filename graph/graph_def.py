from langgraph.graph import StateGraph
from langgraph.checkpoint.memory import MemorySaver  # ✅ updated import

from .nodes.embed_query import embed_query
from .nodes.retrieve_template import retrieve_template
from .nodes.dynamic_layout import dynamic_layout
from .nodes.generate_ppt import generate_ppt


def build_graph():
    graph = StateGraph(dict)

    # Define nodes
    graph.add_node("embed_query", embed_query)
    graph.add_node("retrieve_template", retrieve_template)
    graph.add_node("dynamic_layout", dynamic_layout)
    graph.add_node("generate_ppt", generate_ppt)

    # Define edges
    graph.add_edge("embed_query", "retrieve_template")
    graph.add_edge("retrieve_template", "dynamic_layout")
    graph.add_edge("dynamic_layout", "generate_ppt")

    # Entry point
    graph.set_entry_point("embed_query")

    # ✅ Compile into executable
    
    app = graph.compile()

    return app
