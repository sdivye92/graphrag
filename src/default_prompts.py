DEFAULT_KG_TRIPLET_EXTRACT_TMPL = (
    "Some text is provided below. Given the text, extract up to "
    "{max_knowledge_triplets} "
    "knowledge triplets in the form of (subject, predicate, object). Avoid stopwords.\n"
    "---------------------\n"
    "Example:"
    "Text: Alice is Bob's mother."
    "Triplets:\n(Alice, is mother of, Bob)\n"
    "Text: Philz is a coffee shop founded in Berkeley in 1982.\n"
    "Triplets:\n"
    "(Philz, is, coffee shop)\n"
    "(Philz, founded in, Berkeley)\n"
    "(Philz, founded in, 1982)\n"
    "---------------------\n"
    "Text: {text}\n"
    "Triplets:\n"
)

SUMMARY_PROMPT = """
You are given relationships
from a knowledge graph.

Summarize:

- Main entities
- Main theme
- Key relationships

GRAPH:

{text}
"""

ANSWER_PROMPT = """
Community Summary:

{summary}

Question:

{question}

Answer using only
the provided summary.
"""

AGGREGATE_PROMPT = """
Question:

{question}

Intermediate Answers:

{answers}

Create one final answer.
"""
