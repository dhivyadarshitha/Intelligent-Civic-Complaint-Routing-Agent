from typing import TypedDict
from langgraph.graph import StateGraph, END


class ComplaintState(TypedDict):
    complaint: str
    category: str
    department: str


def classify_complaint(state: ComplaintState):
    text = state["complaint"].lower()

    if "road" in text or "pothole" in text:
        category = "Road Maintenance"
        department = "Road Maintenance Department"

    elif "garbage" in text or "waste" in text:
        category = "Sanitation"
        department = "Sanitation Department"

    elif "light" in text or "electricity" in text:
        category = "Electricity"
        department = "Electrical Department"

    elif "water" in text or "leakage" in text:
        category = "Water Supply"
        department = "Water Supply Department"

    else:
        category = "Unknown"
        department = "Clarification Required"

    return {
        "category": category,
        "department": department
    }


graph_builder = StateGraph(ComplaintState)

graph_builder.add_node("classify", classify_complaint)

graph_builder.set_entry_point("classify")

graph_builder.add_edge("classify", END)

complaint_agent = graph_builder.compile()


def analyze_complaint(complaint):
    result = complaint_agent.invoke({
        "complaint": complaint,
        "category": "",
        "department": ""
    })

    return result["category"], result["department"]