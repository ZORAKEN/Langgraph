

from typing import TypedDict, Annotated
import operator

from langgraph.graph import StateGraph, START, END


# 1. Define State
class State(TypedDict):
    messages: Annotated[list, operator.add]


# 2. Define first node
def node1(state: State):
    return {
        "messages": ["Hello from Node 1"]
    }


# 3. Define second node
def node2(state: State):
    return {
        "messages": ["Hello from Node 2"]
    }


# 4. Create graph
graph = StateGraph(State)


# 5. Add nodes
graph.add_node("node1", node1)
graph.add_node("node2", node2)


# 6. Define execution order
graph.add_edge(START, "node1")
graph.add_edge("node1", "node2")
graph.add_edge("node2", END)


# 7. Compile graph
app = graph.compile()


# 8. Execute graph
result = app.invoke({
    "messages": ["Initial message"]
})


print(result)
