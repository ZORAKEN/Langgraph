from typing import TypedDict

class State(TypedDict):

    question: str

    data_available: bool

    answer: str

def retrieve_data(state):

    print("Retrieving information")

    return {
        "data_available": True
    }


def generate_answer(state):

    print("Generating answer")

    return {
        "answer": "Information successfully retrieved."
    }


def ask_for_data(state):

    print("More information is required")

    return {
        "answer": "Insufficient information."
    }
  def check_data(state):

    if state["data_available"]:

        return "generate"

    else:

        return "ask"
builder = StateGraph(State)

builder.add_node("retrieve", retrieve_data)

builder.add_node("generate", generate_answer)

builder.add_node("ask", ask_for_data)

builder.add_edge(START, "retrieve")

builder.add_conditional_edges(
    "retrieve",
    check_data,
    {
        "generate": "generate",
        "ask": "ask"
    }
)

builder.add_edge("generate", END)

builder.add_edge("ask", END)

graph = builder.compile()

#Invoke the graph

result = graph.invoke({

    "question": "Explain Anti-gravity",

    "data_available": False,

    "answer": ""

})
