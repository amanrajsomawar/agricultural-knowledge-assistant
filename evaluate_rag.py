
import pickle
import importlib
import pandas as pd

try:
    SentenceTransformer = importlib.import_module(
        "sentence_transformers"
    ).SentenceTransformer
except ModuleNotFoundError as error:
    if error.name != "sentence_transformers":
        raise
    raise ModuleNotFoundError(
        "sentence-transformers is required. Install it with: "
        "pip install sentence-transformers"
    ) from error

try:
    faiss = importlib.import_module("faiss")
except ModuleNotFoundError as error:
    if error.name != "faiss":
        raise
    raise ModuleNotFoundError(
        "FAISS is required. Install it with: pip install faiss-cpu"
    ) from error

# Load vector database
faiss_index = faiss.read_index("vector_store/faiss_index.bin")

with open("vector_store/chunks.pkl", "rb") as file:
    chunks = pickle.load(file)

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Evaluation questions
evaluation_questions = [
    ("What is integrated nutrient management?", "answerable"),
    ("What are the benefits of organic fertilizers?", "answerable"),
    ("How can farmers improve soil fertility?", "answerable"),
    ("What are the principles of sustainable agriculture?", "answerable"),
    ("What are the different methods of irrigation?", "answerable"),
    ("What is the importance of crop rotation?", "answerable"),
    ("What are the benefits of green manure?", "answerable"),
    ("What is the importance of soil testing?", "answerable"),
    ("What occupational safety practices should farmers follow?", "answerable"),
    ("What are the advantages of integrated farming systems?", "answerable"),
    ("Who won the FIFA World Cup in 2022?", "unanswerable"),
    ("What is the capital of Japan?", "unanswerable"),
    ("Who invented the telephone?", "unanswerable"),
    ("What is the current price of Bitcoin?", "unanswerable"),
    ("Who is the CEO of Google?", "unanswerable")
]

# Retrieval function
def retrieve_documents(query, top_k=5):
    query_embedding = embedding_model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = faiss_index.search(query_embedding, top_k)

    results = []

    for score, index in zip(scores[0], indices[0]):
        if index != -1:
            results.append({
                "source": chunks[index]["source"],
                "page": chunks[index]["page"],
                "text": chunks[index]["text"],
                "score": float(score)
            })

    return results

# Evaluate retrieval and abstention
threshold = 0.45
results = []

for question, expected in evaluation_questions:
    retrieved = retrieve_documents(question)

    top_score = retrieved[0]["score"] if retrieved else 0.0
    predicted = "answerable" if top_score >= threshold else "unanswerable"

    results.append({
        "Question": question,
        "Expected": expected,
        "Predicted": predicted,
        "Top Similarity": round(top_score, 4),
        "Correct": expected == predicted,
        "Top Source": retrieved[0]["source"] if retrieved else "None",
        "Top Page": retrieved[0]["page"] if retrieved else None
    })

# Display evaluation results
df_results = pd.DataFrame(results)

print("\nRAG Evaluation Results")
print("=" * 80)
print(df_results.to_string(index=False))

# Calculate metrics
accuracy = df_results["Correct"].mean() * 100

print("\nEvaluation Summary")
print("=" * 80)
print("Total Questions:", len(df_results))
print("Correct Predictions:", df_results["Correct"].sum())
print("Evaluation Accuracy:", round(accuracy, 2), "%")

# Save results
df_results.to_csv("rag_evaluation_results.csv", index=False)

print("\nEvaluation results saved to rag_evaluation_results.csv")
