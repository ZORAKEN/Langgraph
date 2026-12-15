#Unlike sequential execution, the three independent nodes can execute concurrently. LangGraph waits for all three branches before executing combine.
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define state
class State(TypedDict):
    price: int
    rating: float
    stock: str
    summary: str

# 2. Define independent nodes
def check_price(state: State):
    return {"price": 799}

def check_rating(state: State):
    return {"rating": 4.5}

def check_stock(state: State):
    return {"stock": "Available"}

# 3. Combine results
def combine_results(state: State):
    return {
        "summary": (
            f"Price: €{state['price']}, "
            f"Rating: {state['rating']}/5, "
            f"Stock: {state['stock']}"
        )
    }

# 4. Build graph
builder = StateGraph(State)

builder.add_node("price", check_price)
builder.add_node("rating", check_rating)
builder.add_node("stock", check_stock)
builder.add_node("combine", combine_results)

# Start all three branches
builder.add_edge(START, "price")
builder.add_edge(START, "rating")
builder.add_edge(START, "stock")

# Join the branches
builder.add_edge("price", "combine")
builder.add_edge("rating", "combine")
builder.add_edge("stock", "combine")

builder.add_edge("combine", END)

# 5. Compile and run
app = builder.compile()

result = app.invoke({
    "price": 0,
    "rating": 0.0,
    "stock": "",
    "summary": ""
})

print(result)
