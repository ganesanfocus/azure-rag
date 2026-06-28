from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizableTextQuery

from .config import Config


class AzureSearchService:

    def __init__(self):

        self.client = SearchClient(
            endpoint=Config.SEARCH_ENDPOINT,
            index_name=Config.SEARCH_INDEX,
            credential=AzureKeyCredential(Config.SEARCH_KEY)
        )

    def search(self, question: str, top: int = 5):

        vector_query = VectorizableTextQuery(
            text=question,
            fields="text_vector",
            k_nearest_neighbors=10
        )

        results = self.client.search(
            search_text=question,
            vector_queries=[vector_query],
            query_type="semantic",
            semantic_configuration_name=Config.SEARCH_SEMANTIC_CONFIG,
            top=top
        )

        documents = []

        for doc in results:

            documents.append({
                "title": doc.get("title"),
                "chunk": doc.get("chunk"),
                "score": doc.get("@search.reranker_score", 0),
                "chunk_id": doc.get("chunk_id")
            })

        return documents

        