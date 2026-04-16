from flask import render_template, request,Flask,Response
from flipkart.data_ingestion import DataIngestion
from flipkart.rag_chain import RAGChainBuilder

from dotenv import load_dotenv
load_dotenv()


def create_app():
    app=Flask(__name__)
    vector_store=DataIngestion().ingest(load_existing=True)
    rag_chain=RAGChainBuilder(vector_store).build_chain()

    @app.route("/")
    def index():
        return render_template("index.html")
    
    @app.route("/get",methods=["POST"])

    def get_response():
        user_input=request.form['msg']
        response =rag_chain.invoke(
            {"input":user_input},
            config={"configurable":{"session_id":"user_session"}}
        )["answer"]
        return response
    return app

if __name__=="__main__":
    app=create_app()
    app.run(debug=True)