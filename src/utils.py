import pandas as pd
import networkx as nx
from collections import defaultdict
from graspologic.partition import hierarchical_leiden

from langchain_core.documents import Document
from langchain_text_splitters.character import RecursiveCharacterTextSplitter

from src.schema import GraphExtraction
from src.default_prompts import (
    DEFAULT_KG_TRIPLET_EXTRACT_TMPL,
    AGGREGATE_PROMPT,
    SUMMARY_PROMPT,
    ANSWER_PROMPT,
)


def get_document_chunks(dataframe: pd.DataFrame):
    documents = [
        Document(page_content=f"{row['title']}: {row['text']}")
        for _, row in dataframe.iterrows()
    ]
    splitter = RecursiveCharacterTextSplitter(chunk_size=1024, chunk_overlap=20)
    return splitter.split_documents(documents)


def extract_knowledge_triplets(
    structured_llm, chunk: Document, max_knowledge_triplets=10
):
    prompt = DEFAULT_KG_TRIPLET_EXTRACT_TMPL.format(
        max_knowledge_triplets=max_knowledge_triplets, text=chunk.page_content
    )
    return structured_llm.invoke(prompt)


def create_graph(graph_extractions: list[GraphExtraction]):
    graph = nx.Graph()
    # create graph
    for extraction in graph_extractions:
        # add nodes
        for entity in extraction.entities:
            graph.add_node(entity.name, entity.entity_type, entity.description)

        # add edges
        for relationship in extraction.relationships:
            graph.add_edge(
                relationship.source,
                relationship.target,
                relationship.relation,
                relationship.description,
            )
    return graph


def detect_communities(graph: nx.Graph, max_cluster_size: int = 5):

    clusters = hierarchical_leiden(graph, max_cluster_size=max_cluster_size)

    communities = defaultdict(list)
    for cluster in clusters:
        if cluster.is_final_cluster:
            communities[cluster.parent_cluster].append(cluster.node)

    return communities


def build_community_text(graph: nx.Graph, communities):

    community_text = {}
    for community_id, nodes in communities.items():
        lines = []
        node_set = set(nodes)
        for source, target, attrs in graph.edges(data=True):
            if source in node_set and target in node_set:
                relation = attrs.get("relation", "RELATED_TO")
                description = attrs.get("description", "")
                lines.append(
                    f"{source} -> " f"{target} -> " f"{relation} -> " f"{description}"
                )
        community_text[community_id] = "\n".join(lines)

    return community_text


def summarize_community(llm, community_text: str):
    prompt = SUMMARY_PROMPT.format(text=community_text)
    return llm.invoke(prompt).content


def build_community_summaries(community_text):
    summaries = {}
    for cid, text in community_text.items():
        print(f"Summarizing community {cid}")
        summaries[cid] = summarize_community(text)

    return summaries


def answer_from_summary(llm, summary: str, question: str):
    prompt = ANSWER_PROMPT.format(summary=summary, question=question)
    return llm.invoke(prompt).content


def aggregate_answers(llm, question: str, answers: list[str]):
    prompt = AGGREGATE_PROMPT.format(question=question, answers="\n\n".join(answers))
    return llm.invoke(prompt).content
