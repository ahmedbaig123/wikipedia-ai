# 🤖 Wikipedia AI: Machine Learning Explorer

A simple **RAG (Retrieval-Augmented Generation)** app that reads the *Simple English Wikipedia* article on **Machine Learning** and answers questions based only on that content.

---

## 🚀 Features

* 🔍 Extracts only relevant article content (no ads or sidebars)
* 🧠 Converts text into embeddings using `all-mpnet-base-v2`
* ⚡ Fast retrieval using **FAISS vector database**
* 🤖 Generates answers using **Llama 3.3 (via Groq)**
* 📚 Answers are grounded strictly in the Wikipedia article

---

## 🛠️ Tech Stack

* Python
* BeautifulSoup (for scraping)
* FAISS (vector store)
* HuggingFace Embeddings
* Groq API (Llama 3.3)
* LangChain

---

## 📂 Project Workflow

1. **Scrape Wikipedia Article**

   * Use `BeautifulSoup` + `SoupStrainer`
   * Extract only the main content

2. **Split Text**

   * Break article into smaller chunks

3. **Create Embeddings**

   * Use `all-mpnet-base-v2` model

4. **Store in FAISS**

   * Save embeddings for fast similarity search

5. **Ask Questions**

   * Retrieve relevant chunks
   * Pass them to Llama 3.3 for answer generation

---

## ⚙️ Installation

```bash
git clone https://github.com/ahmedbaig123/wikipedia-ai
cd wikipedia-ai
pip install -r requirements.txt
```

---

## 🔑 Setup

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Usage

Run the app:

```bash
python app.py
```

Then ask questions like:

```
What is machine learning?
How do machines learn?
What are types of machine learning?
```

---

## 🎯 Goal

This project demonstrates how to build a **basic RAG pipeline** using:

* Real-world data (Wikipedia)
* Vector search (FAISS)
* LLM inference (Groq)

---

## 📌 Future Improvements

* Add support for multiple Wikipedia articles
* Build a web UI (Streamlit / React)
* Add chat memory
* Improve retrieval accuracy

---

## 🤝 Contributing

Feel free to fork and improve this project!

---

## 📜 License

MIT License


