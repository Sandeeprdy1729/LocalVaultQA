# LocalVaultQA

**LocalVaultQA** is a privacy-first, verified, and high-performance **Local RAG (Retrieval-Augmented Generation)** application. It leverages **Ollama** for state-of-the-art local LLMs and embeddings, and **Cosdata** as a lightweight, blazing-fast vector database with Hybrid Search capabilities.

<img width="1642" height="1281" alt="Screenshot at Feb 06 11-57-36" src="https://github.com/user-attachments/assets/d091a26e-b811-48a5-a751-d97165125f3c" />


## 🏗️ Architecture

The system is designed for simplicity and performance, running entirely on your local machine.

```mermaid
graph TD
    User[User] -->|Interacts| UI[Streamlit UI]
    UI -->|Uploads PDF| RAG[RAG Engine]
    UI -->|Queries| RAG

    subgraph "Local Infrastructure"
        RAG -->|Generates Embeddings| Ollama[Ollama]
        RAG -->|Generates Answer| OllamaLLM[Ollama]
        RAG -->|Stores/Retrieves Vectors| Cosdata[Cosdata Vector DB]
    end

    Cosdata -->|Dense Index | Storage[(Vector Storage)]
    Cosdata -->|Sparse Index | Storage
```

## ✨ Features

- **Hybrid Search 🚀**: Combines **Dense Vector Search** (Semantic understanding) and **BM25/TF-IDF** (Keyword matching) for superior retrieval accuracy.
- **Privacy-First 🛡️**: 100% local execution. No data leaves your machine.
- **Seamless Authentication 🔑**: Custom Docker setup automatically handles Cosdata admin keys. No config hell.
- **Model Agnostic 🧠**: Powered by Ollama—easily swap between Llama 3, Gemma, Mistral, etc.
- **Interactive UI 💻**: Built with Streamlit for chat, file uploads, and search mode toggling.

## 🚀 Getting Started

### Prerequisites
- **Docker** & **Docker Compose**
- **Python 3.10+**
- **Ollama** (Running locally)
  - Pull models: `ollama pull gemma3:12b` and `ollama pull nomic-embed-text`

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/harishkotra/localvaultqa.git
    cd localvaultqa
    ```

2.  **Start Infrastructure**
    This spins up the Cosdata Vector DB with our seamless auth script.
    ```bash
    docker-compose up -d
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the App**
    ```bash
    streamlit run app.py
    ```

## 💡 Usage

1.  **Upload**: Drag & Drop a PDF into the sidebar.
2.  **Index**: Click "Index Docs" to chunk and store your document.
3.  **Search**:
    - Select **Hybrid** (Recommended) for best results.
    - Select **Dense** for pure semantic search.
    - Select **Text** for keyword search.
4.  **Ask**: Chat with your document in the main window!

## 🔧 How to Extend

-   **Add Re-Ranking**: Integrate a Cross-Encoder (like `ms-marco-MiniLM`) to re-rank the Hybrid search results for even higher precision.
-   **Multi-Modal RAG**: Update `rag.py` to use `llava` in Ollama and store image embeddings in Cosdata to search across text and images.
-   **Persistent Chat History**: Connect a lightweight SQLite DB to `app.py` to save conversation sessions.
-   **Agentic Capabilities**: Give the RAG engine tools (web search, calculator) using an agent framework like LangChain or Swarm.

---

**Built with ❤️ using Cosdata & Ollama.**
