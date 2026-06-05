import pandas as pd
from langchain_google_genai.chat_models import ChatGoogleGenerativeAI
from src.utils import (
    answer_from_summary,
    aggregate_answers,
)


class GraphRAG:
    def __init__(self, llm: ChatGoogleGenerativeAI, summaries):
        self.summaries = summaries
        self.llm = llm

    def query(self, question: str):
        answers = []
        for _, summary in self.summaries.items():
            answer = answer_from_summary(self.llm, summary, question)
            answers.append(answer)

        final_answer = aggregate_answers(self.llm, question, answers)
        return final_answer
