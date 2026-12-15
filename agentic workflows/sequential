
from langgraph.graph import StateGraph, START, END

def receive(state):
    return {"message": "Report received"}

def clean(state):
    return {"message": "Report cleaned"}

def analyse(state):
    return {"message": "Report analysed"}

builder = StateGraph(dict)

builder.add_node("receive", receive)
builder.add_node("clean", clean)
builder.add_node("analyse", analyse)

builder.add_edge(START, "receive")
builder.add_edge("receive", "clean")
builder.add_edge("clean", "analyse")
builder.add_edge("analyse", END)

app = builder.compile()
print(app.invoke({"message": ""}))
