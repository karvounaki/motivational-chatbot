import requests
from bs4 import BeautifulSoup

def get_wikipedia_summary(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    paragraphs = soup.select("p")
    content = "\n".join([p.text for p in paragraphs if p.text.strip() != ""])
    return content[:4000]  # Limit to first 4000 characters to avoid token overload

# from langchain_community.document_loaders import WikipediaLoader
# from langchain.vectorstores import FAISS
# from langchain.embeddings import OpenAIEmbeddings

# docs = WikipediaLoader(query="David Goggins", load_max_docs=1).load()
# # Convert to vector store & use Retriever as memory/input

# retriever = FAISS.from_documents(docs, OpenAIEmbeddings()).as_retriever()
