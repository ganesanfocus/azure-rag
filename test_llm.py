from app.llm import AzureOpenAIService

llm = AzureOpenAIService()

documents = [

    {
        "chunk":
        """
        AI Text-to-SQL

        Invoice Automation

        Journal Summarization
        """
    }

]

answer = llm.generate_answer(
    "List AI Projects",
    documents
)

print(answer)