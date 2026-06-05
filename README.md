# GraphRAG

Exploring different implementations of GraphRAG.


## Implementations

- Simple -> Bare minimum
    - create communities
    - summarize communities
    - get answer based on each community summary
    - aggregate all answers from community

### TODO

```
AI
├── LLMs
│   ├── RAG
│   └── Agents
└── Vision
```
- Integrate different level summary from hierarchical communities and using them.
    - What are the major themes? -> level 0
    - Tell me about LLMs. -> level 1
    - Tell me about RAG. -> level 2
- Integrate semantic search on the summaries to get relevant summary and use that to answer.
- Add node traversal to get relevant info (nodes -> description)
- Integrate neo4j
- Implement Hybrid approach
    - retrieve using graph and semantic
    - reciprocal ranking (weighted)
    - answer based on that.
