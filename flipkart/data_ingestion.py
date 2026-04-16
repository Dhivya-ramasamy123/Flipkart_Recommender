from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from flipkart.data_convertor import Dataconverter
from flipkart.config import Config
from langchain.embeddings import HuggingFaceEmbeddings

class DataIngestion:
    def __init__(self):
        self.embedding =HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)

        self.vstore=AstraDBVectorStore(
            embedding=self.embedding,
            collection_name="Flipkart",
            api_endpoint=Config.ASTRA_DB_API_ENDPOINT,
            token=Config.ASTRA_DB_APPLICATION_TOKEN,
            namespace=Config.ASTRA_DB_KEYSPACE
        )

    def ingest(self,load_existing=True):
        if load_existing==True:
            return self.vstore
        docs=Dataconverter("data/flipkart_product_review.csv").convert()
        self.vstore.add_documents(docs)
        return self.vstore
          
