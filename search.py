from typing import Dict, List

def search_documents(
    query: str,
    filters: Dict[str, str],
    limit: int = 10,
) -> List[Dict]:
    results = []
    for i in range(limit):
        results.append({
            "id": i + 1,
            "title": f"文档{i+1}",
            "snippet": f"与「{query}」相关的内容片段...",
            "filter_applied": filters,
        })
    return results


if __name__ == "__main__":
    result = search_documents(
        query="RAG检索增强",
        filters={"source": "论文", "year": "2024"},
        limit=3,
    )
    print(result)