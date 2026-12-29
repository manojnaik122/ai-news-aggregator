# AI News Aggregator 📰

An AI-powered news aggregation platform that automatically collects technology news from multiple RSS feeds, processes and stores articles, and generates concise summaries using Large Language Models (LLMs).

The project aims to make technology news easier to discover, understand and explore through AI-powered processing.

## 🚀 Features

- **Automated RSS Ingestion:** Collects technology news from TechCrunch, The Verge and Ars Technica.
- **Data Preprocessing:** Cleans HTML content, removes unnecessary whitespace and normalizes article URLs.
- **Duplicate Detection:** Identifies duplicate articles to avoid storing the same news multiple times.
- **AI-Powered Summarization:** Uses Groq LLMs to generate concise summaries of collected articles.
- **Persistent Storage:** Stores article information in a MySQL database using SQLAlchemy.
- **Backend API:** Uses FastAPI to expose backend functionality.
- **Vector Database Integration:** Includes ChromaDB components for storing and working with article embeddings.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python 3.13 |
| AI / LLM | Groq, LangChain |
| Backend | FastAPI, Uvicorn |
| Database | MySQL, SQLAlchemy |
| Vector Database | ChromaDB |
| Data Collection | Feedparser |
| Embeddings | Sentence Transformers |
| Dashboard | Streamlit |
| Package Manager | uv |

## 🏗️ System Architecture

```text
        RSS NEWS SOURCES
       /       |        \
 TechCrunch  The Verge  Ars Technica
       \       |        /
        RSS COLLECTION
               |
        DATA PREPROCESSING
               |
       DUPLICATE DETECTION
               |
         MYSQL DATABASE
               |
       AI SUMMARIZATION
          (Groq LLM)
               |
       FASTAPI BACKEND
               |
        FRONTEND / DASHBOARD
```

## ⚙️ Project Workflow

1. Fetch articles from multiple technology news RSS feeds.
2. Extract article titles, descriptions, URLs, sources and publication dates.
3. Clean and preprocess the collected information.
4. Normalize URLs and remove duplicate articles.
5. Store processed articles in MySQL.
6. Generate concise summaries using Groq-powered LLM processing.
7. Make processed news available through the backend application.

## 📂 Project Structure

```text
ai-news-aggregator/
│
├── app/
│   ├── api/
│   │   └── main.py
│   │
│   ├── ingestion/
│   │   └── rss_collector.py
│   │
│   ├── preprocessing/
│   │   └── cleaner.py
│   │
│   ├── vector_store/
│   │   └── chroma_store.py
│   │
│   └── ...
│
├── frontend/
│
├── data/
│
├── pyproject.toml
├── uv.lock
├── Dockerfile
└── README.md
```

*The structure above highlights the main known components; additional files and modules are omitted.*

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ai-news-aggregator
```

### 2. Install uv

```bash
pip install uv
```

### 3. Install project dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure the database credentials and Groq API key using the variable names expected by the application.

Never commit API keys or database passwords to GitHub.

### 5. Run the FastAPI backend

```bash
uv run uvicorn app.api.main:app --reload
```

### 6. Access API documentation

Open:

```text
http://127.0.0.1:8000/docs
```

## 🧠 AI and Data Processing

The application uses Groq-powered language models to generate summaries from collected news articles.

The project also includes ChromaDB and Sentence Transformers components for vector-based information processing.

## 🔮 Future Improvements

- Complete semantic search across collected articles.
- Implement a fully functional RAG-based news assistant.
- Add personalized news recommendations.
- Improve news categorization and sentiment analysis.
- Enhance deployment and resource optimization.

## 🎯 Project Objective

The primary objective is to combine automated data collection, database management and Large Language Models to build an intelligent news aggregation system.

Instead of manually visiting multiple technology news websites, users can access processed and summarized news through a centralized application.

## 👨‍💻 Author

**Manoj Madev Naik**

AI & Machine Learning Student | BMS College of Engineering

- GitHub: [manojnaik122](https://github.com/manojnaik122)
- LinkedIn: [Manoj Naik](https://linkedin.com/in/manoj-naik-a81475385)

---

⭐ If you find this project interesting, consider giving it a star!
