"""LangGraph workflow definition."""
from langgraph.graph import StateGraph, END
from app.models import WorkflowState
from app.workflow_nodes import (
    video_loader_node,
    product_detection_node,
    best_frame_picker_node,
    segmentation_node,
    enhancement_node,
    marketing_analysis_node
)
from app.gemini_client import GeminiClient


def create_workflow(gemini_client: GeminiClient):
    """Create and compile the LangGraph workflow."""
    
    # Create graph with WorkflowState
    graph = StateGraph(WorkflowState)
    
    # Add nodes with gemini_client bound
    graph.add_node("video_loader", lambda state: video_loader_node(state, gemini_client))
    graph.add_node("product_detection", lambda state: product_detection_node(state, gemini_client))
    graph.add_node("best_frame_picker", lambda state: best_frame_picker_node(state, gemini_client))
    graph.add_node("segmentation", lambda state: segmentation_node(state, gemini_client))
    graph.add_node("enhancement", lambda state: enhancement_node(state, gemini_client))
    graph.add_node("marketing_analysis", lambda state: marketing_analysis_node(state, gemini_client))
    
    # Set entry point
    graph.set_entry_point("video_loader")
    
    # Wire nodes in sequence (added marketing_analysis as final node)
    graph.add_edge("video_loader", "product_detection")
    graph.add_edge("product_detection", "best_frame_picker")
    graph.add_edge("best_frame_picker", "segmentation")
    graph.add_edge("segmentation", "enhancement")
    graph.add_edge("enhancement", "marketing_analysis")
    graph.add_edge("marketing_analysis", END)
    
    # Compile graph
    return graph.compile()
