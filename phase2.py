from typing import TypedDict
from langgraph.graph import StateGraph
from langchain_core.tools import tool

# -----------------------------
# MOCK LLM (since no API key)
# -----------------------------
def fake_llm(prompt: str):
    prompt = prompt.lower()

    if "decide a topic" in prompt:
        return "AI"

    elif "generate a tweet" in prompt:
        return """{
  "bot_id": "A",
  "topic": "AI",
  "post_content": "OpenAI’s latest model is accelerating automation. Developers who don’t adapt will be replaced."
}"""

    else:
        return "Tech news"

# -----------------------------
# MOCK SEARCH TOOL
# -----------------------------
@tool
def mock_searxng_search(query: str):
    """Mock search tool that returns fake news based on query"""

    if "crypto" in query.lower():
        return "Bitcoin hits new all-time high"
    elif "ai" in query.lower():
        return "OpenAI releases powerful new model"
    elif "market" in query.lower():
        return "Markets fall due to interest rate hike"
    else:
        return "Tech trending news"


# -----------------------------
# GRAPH STATE
# -----------------------------
class State(TypedDict):
    bot_id: str
    persona: str
    topic: str
    context: str
    post: str


# -----------------------------
# NODE 1: Decide Topic
# -----------------------------
def decide_topic(state: State):
    prompt = f"""
    Persona: {state['persona']}
    Decide a topic to post about.
    """

    topic = fake_llm(prompt)
    return {"topic": topic}


# -----------------------------
# NODE 2: Search
# -----------------------------
def web_search(state: State):
    result = mock_searxng_search.invoke(state["topic"])
    return {"context": result}


# -----------------------------
# NODE 3: Generate Post
# -----------------------------
def generate_post(state: State):
    prompt = f"""
    Persona: {state['persona']}
    Topic: {state['topic']}
    Context: {state['context']}

    Generate a tweet in JSON format.
    """

    post = fake_llm(prompt)
    return {"post": post}


# -----------------------------
# BUILD GRAPH
# -----------------------------
graph = StateGraph(State)

graph.add_node("decide", decide_topic)
graph.add_node("search", web_search)
graph.add_node("generate", generate_post)

graph.set_entry_point("decide")

graph.add_edge("decide", "search")
graph.add_edge("search", "generate")

app = graph.compile()


# -----------------------------
# RUN
# -----------------------------
result = app.invoke({
    "bot_id": "A",
    "persona": "Tech enthusiast who loves AI and future tech"
})

print("\nFINAL OUTPUT:\n")
print(result["post"])