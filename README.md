🛍️ Flipkart Product Recommender System (RAG-based Chatbot)

An AI-powered chatbot that recommends Flipkart products using Retrieval-Augmented Generation (RAG).
This system combines vector search (Astra DB) with LLMs (Groq) to provide intelligent, context-aware product suggestions.

Features
--->Semantic product search using embeddings
--->Context-aware responses using chat history
--->Chatbot-style UI (Flask + Bootstrap)
--->Fast responses using Groq LLM
--->Scalable vector storage with Astra DB

Tech Stack

Backend: Flask
LLM: Groq (LLaMA models)
Embeddings: Hugging Face (BGE / E5 models)
Vector DB: Astra DB
Framework: LangChain
Frontend: HTML, CSS, Bootstrap

How It Works
--->User enters a query in chatbot
--->Query is converted into embeddings
--->Astra DB retrieves similar product data
--->Retrieved context is passed to LLM
--->LLM generates a final response

RAG Pipeline

User Query
   ↓
Embedding Model
   ↓
Astra DB (Vector Search)
   ↓
Relevant Documents
   ↓
Groq LLM
   ↓
Final Answer