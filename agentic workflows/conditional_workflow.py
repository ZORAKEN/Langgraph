
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define state
class State(TypedDict):
    price: int
    recommendation: str

# 2. Define node
def check_price(state: State):
    return {}

def buy_or_wait(state: State):
    if state["price"] < 500:
        return {"recommendation": "Buy the product!"}
    else:
        return {"recommendation": "Wait for a discount."}

# 3. Define routing function
def decide(state: State):
    if state["price"] < 500:
        return "buy"
    else:
        return "wait"

# 4. Build graph
builder = StateGraph(State)

builder.add_node("check_price", check_price)
builder.add_node("recommendation", buy_or_wait)

builder.add_edge(START, "check_price")

# Conditional routing
builder.add_conditional_edges(
    "check_price",
    decide,
    {
        "buy": "recommendation",
        "wait": "recommendation"
    }
)

builder.add_edge("recommendation", END)

# 5. Compile and execute
app = builder.compile()

result = app.invoke({
    "price": 799,
    "recommendation": ""
})

print(result)
