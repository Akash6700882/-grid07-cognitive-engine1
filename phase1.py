from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# -----------------------------
# STEP 1: Load Embedding Model
# -----------------------------
embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# -----------------------------
# STEP 2: Define Bot Personas
# -----------------------------
bots = [
    {
        "id": "A",
        "text": "I believe AI and crypto will solve all human problems. I love Elon Musk and space."
    },
    {
        "id": "B",
        "text": "I believe tech monopolies are destroying society. I hate AI and billionaires."
    },
    {
        "id": "C",
        "text": "I care about markets, trading, interest rates and making money."
    }
]

# -----------------------------
# STEP 3: Store in Vector DB
# -----------------------------
texts = [bot["text"] for bot in bots]
metadatas = [{"id": bot["id"]} for bot in bots]

db = Chroma.from_texts(
    texts=texts,
    embedding=embedding,
    metadatas=metadatas
)

# -----------------------------
# STEP 4: Routing Function
# -----------------------------


def route_post_to_bots(post_content: str, threshold: float = 0.35):
    results = db.similarity_search_with_score(post_content, k=3)

    matched_bots = []

    for doc, score in results:
        similarity = 1 / (1 + score)

        print(f"Bot {doc.metadata['id']} similarity: {similarity:.2f}")

        if similarity > threshold:
            matched_bots.append(doc.metadata["id"])

    return matched_bots

# -----------------------------
# STEP 5: Test it
# -----------------------------
if __name__ == "__main__":
    post = "Stock market crash due to interest rate hike"

    print("\nPost:", post)
    matched = route_post_to_bots(post)

    print("\nMatched Bots:", matched)