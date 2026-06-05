from langchain_google_genai.chat_models import ChatGoogleGenerativeAI

from src.schema import GraphExtraction

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    temperature=1.0,
)
structured_llm = llm.with_structured_output(GraphExtraction)
