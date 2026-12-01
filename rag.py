from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


class MedicalRAG:

    def __init__(self):
        self.vectorstore = None

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def load_report(self, report_text):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(report_text)

        self.vectorstore = FAISS.from_texts(
            chunks,
            self.embeddings
        )

    def retrieve(self, question):

        if self.vectorstore is None:
            return "No report loaded."

        docs = self.vectorstore.similarity_search(
            question,
            k=2
        )

        context = ""

        for doc in docs:
            context += doc.page_content + "\n"

        return context