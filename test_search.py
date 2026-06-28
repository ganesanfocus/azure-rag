from app.search import AzureSearchService

service = AzureSearchService()

results = service.search(
    "List all AI Projects"
)

for index, item in enumerate(results, start=1):

    print("=" * 80)
    print(f"Result {index}")
    print("=" * 80)
    print(item["title"])
    print()
    print(item["chunk"])