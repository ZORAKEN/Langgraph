pip install langgraph langchain langchain-openai
export OPENAI_API_KEY="your_api_key"

from langchain_core.tools import tool

@tool
def search_laptops(budget: int):
    """Search for laptops within a given budget."""

    laptops = [
        {"name": "Laptop A", "price": 850},
        {"name": "Laptop B", "price": 950},
        {"name": "Laptop C", "price": 1200}
    ]

    return [
        laptop for laptop in laptops
        if laptop["price"] <= budget
    ]

@tool
def calculate_discount(price: float, discount: float):
    """Calculate the final price after discount."""

    return price - (price * discount / 100)

tools = [search_laptops, calculate_discount]
#Calling the LLM
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)


def agent(state):
    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

result = app.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Find laptops under €1000"
        }
    ]
})

print(result["messages"][-1].content)

#   1. The user sends a message.
# 2. The LLM analyses the request.
# 3. The LLM decides whether a tool is required.
# 4. It returns either a normal response or a tool-call request.
