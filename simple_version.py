import pandas as pd
from src.graphrag import GraphRAG
from src.llm import structured_llm, llm
from src.utils import (
    build_community_summaries,
    build_community_text,
    get_document_chunks,
    extract_knowledge_triplets,
    create_graph,
    detect_communities,
)

news = pd.read_csv(
    "https://raw.githubusercontent.com/tomasonjo/blog-datasets/main/news_articles.csv"
)

chunks = get_document_chunks(news)
graph_extractions = [
    extract_knowledge_triplets(structured_llm, chunk) for chunk in chunks
]
graph = create_graph(graph_extractions)
communities = detect_communities(graph)
community_text = build_community_text(graph, communities)
summaries = build_community_summaries(community_text)

rag = GraphRAG(llm, summaries)
response = rag.query("Tell me about lunar missions")

print(communities)
