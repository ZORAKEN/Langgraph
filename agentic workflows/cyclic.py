
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define state
class State(TypedDict):
    attempts: int
    score: int

# 2. Generate recommendation
def generate(state: State):
    new_attempt = state["attempts"] + 1

    # Simulate improving quality
    new_score = new_attempt * 3

    return {
        "attempts": new_attempt,
        "score": new_score
    }

# 3. Decide whether to repeat
def check_quality(state: State):
    if state["score"] >= 8:
        return "done"
    elif state["attempts"] >= 3:
        return "done"
    else:
        return "retry"

# 4. Build graph
builder = StateGraph(State)

builder.add_node("generate", generate)

builder.add_edge(START, "generate")

builder.add_conditional_edges(
    "generate",
    check_quality,
    {
        "retry": "generate",
        "done": END
    }
)

# 5. Compile and run
app = builder.compile()

result = app.invoke({
    "attempts": 0,
    "score": 0
})

print(result)
