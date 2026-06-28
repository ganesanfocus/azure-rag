from flask import Blueprint, jsonify, request

from app.search import AzureSearchService
from app.llm import AzureOpenAIService

rag_bp = Blueprint("rag", __name__)

search_service = AzureSearchService()
llm_service = AzureOpenAIService()


@rag_bp.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the RAG API"})

@rag_bp.route("/ask", methods=["POST"])
def ask():

    try:

        data = request.get_json()

        if not data:
            return jsonify({"error": "Request body is missing"}), 400

        question = data.get("question")

        if not question:
            return jsonify({"error": "Question is required"}), 400

        # Retrieve documents from Azure AI Search
        documents = search_service.search(question)

        if len(documents) == 0:
            return jsonify(
                {
                    "question": question,
                    "answer": "No relevant documents found.",
                    "sources": []
                }
            )

        # Generate answer using Azure OpenAI
        answer = llm_service.generate_answer(
            question,
            documents
        )

        # Build citations
        sources = []

        for doc in documents:

            sources.append(
                {
                    "title": doc["title"],
                    "score": doc["score"]
                }
            )

        return jsonify(
            {
                "question": question,
                "answer": answer,
                "sources": sources
            }
        )

    except Exception as ex:

        return jsonify(
            {
                "error": str(ex)
            }
        ), 500