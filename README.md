# AI Candidate Retrieval System

## 🚀 Overview

This project is an AI-powered candidate retrieval system designed to automate the process of discovering relevant profiles from a predefined dataset of candidate LinkedIn profiles.
This system follows an offline ingestion and online retrieval architecture for efficient candidate search.

It eliminates manual effort by:
- Extracting candidate data from LinkedIn
- Generating structured summaries
- Enabling intelligent prompt-based search

This system combines structured metadata with semantic search to provide accurate and efficient candidate discovery. 

---

## 🧠 Problem Statement

Manually searching through LinkedIn profiles is:
- Time-consuming
- Inefficient
- Not scalable

This system converts a fixed dataset of candidate profiles into a searchable AI-powered system.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Excel Input - Metadata] --> B[LinkedIn Scraper]
    B --> C[PDF Download]
    C --> D[Text Extraction]
    D --> E[Text Cleaning]
    E --> F[Summary Generation]
    F --> G[Chunking]
    G --> H[Embeddings - BGE]
    H --> I[Vector Database - Chroma]
    I --> J[Query Router]
    J --> K[Result Generation]
```

---

## ⚙️ Tech Stack

- Python 3.11  
- Poetry (dependency management)  
- Playwright (LinkedIn automation)  
- PyPDF (PDF parsing)  
- Sentence Transformers (BGE embeddings)  
- ChromaDB (vector database)  
- FastAPI (API layer - planned)

---

## ⚠️ Authentication Constraint

- LinkedIn login must be performed using email and password
- Third-party login methods (Google, Apple, SSO) are not supported due to automation limitations

---

## 📦 Features

- LinkedIn profile → PDF extraction
- Structured candidate summaries
- Prompt-based search (no manual filtering required)
- Hybrid retrieval using metadata filtering and semantic search
- Metadata-driven accuracy
- Persistent vector storage
- Skips already processed profiles to avoid redundant work

---

## 🎯 Key Design Decisions

- Used Playwright instead of Selenium for better handling of dynamic LinkedIn pages  
- Implemented manual login with session reuse to avoid bot detection  
- Combined structured metadata with unstructured profile data for improved accuracy  
- Designed hybrid retrieval (metadata + embeddings) for better precision and recall  
- Precomputed summaries to reduce query-time computation
- Treated LinkedIn as the single source of truth to eliminate inconsistencies and simplify data modeling
- Candidate filenames are generated using normalized Excel names to ensure consistency and readability
- Duplicate names are handled using incremental suffixes (e.g., Rahul_Sharma, Rahul_Sharma_2)
- Excel is treated as the source of identity, while LinkedIn is used only for data enrichment

---

## 🧩 Pipeline Flow

## 🧩 Pipeline Flow

- Read Excel file with candidate metadata  
- Check if profile already processed (skip redundant steps if applicable)  
- Open LinkedIn profiles using Playwright  
- Download "Save to PDF" resumes  
- Extract and clean text  
- Generate structured summaries  
- Chunk text for processing  
- Create embeddings  
- Store in vector database  
- Query using natural language prompts

---

## ♻️ Reprocessing Strategy

- The system avoids redundant processing by checking existing data before execution  
- If a resume PDF already exists, scraping is skipped  
- If embeddings or summaries are already generated, those steps are skipped  
- This ensures efficient re-runs and scalability for larger datasets  

---

## 🧠 Retrieval Strategy

The system uses a hybrid retrieval approach combining structured filtering and semantic search:

- User queries are parsed to extract signals (role, experience, location, etc.)
- Metadata and summary are used to narrow down candidates
- Embeddings are used for semantic understanding and ranking  
- Final results are determined using a hybrid scoring approach combining semantic similarity and structured metadata signals

This ensures:
- Precision for structured queries (e.g., location, experience)
- Strong semantic matching for intent-based queries

---

## 🧠 Query Processing

- User queries are parsed to extract structured signals such as role, domain, location, and experience  
- Default result count is 1 unless specified (e.g., "top 5")  
- Parsed signals are used for filtering and scoring candidates before semantic ranking  

---

## ⚠️ Failure Handling

- The system avoids silent skips to ensure complete data coverage  
- Temporary failures (e.g., page load issues, timing delays, network issues) are handled using retry mechanisms  
- Each profile is retried multiple times before being marked as failed  
- After exhausting retries, failures are explicitly logged with technical reasons for further inspection

---

## 📊 Data Strategy

- Excel is used as an input source containing candidate identifiers and basic metadata (Name, Section, LinkedIn URL, city)  
- LinkedIn profiles are treated as the single source of truth for all candidate information  

- All core attributes including name, role, company, experience, skills etc. are derived from LinkedIn data  
- City information is stored from both sources as:
  - `excel_city`
  - `linkedin_city`

- No reconciliation or comparison is performed between Excel and LinkedIn data  

- LinkedIn URL is treated as the unique identifier for each candidate

---

## ⚠️ Assumptions

- Excel data contains valid and non-empty candidate names  
- Duplicate names are limited and handled using incremental suffixes  
- File naming prioritizes readability over global uniqueness  
- The dataset is relatively stable (no frequent reordering or partial reprocessing)

---

## 🧱 Metadata Design

Each candidate record consists of:

- `name` (from LinkedIn)  
- `section` (from Excel)  
- `linkedin_url` (unique identifier from excel)  
- `excel_city`  
- `linkedin_city`  

Professional attributes such as role, company, experience, skills etc. are derived exclusively from LinkedIn data

---

## 🧠 Summary Structure

Each candidate is summarized with:

- Name
- Current Role (Company + Designation)
- Total Experience
- Location
- Education
- Core Skills
- Domain Expertise
- Career Progression
- Key Strengths  ## doubt
- Key Highlights

---

## 📁 Project Structure
- `data/` stores input files and downloaded resumes
- `portfolio_pipeline/` contains core pipeline logic
- `logs/` stores runtime logs generated during pipeline execution

AI-Candidate-Retrieval-System/
│
├── portfolio_pipeline/
│   ├── ingestion/
│   ├── scraping/
│   ├── document_processing/
│   ├── chunking/
│   ├── embeddings/
│   ├── vectordb/
│   ├── retrieval/
│   ├── summarization/
│   ├── schema/
│   ├── utils/
│   ├── pipeline/
│   └── __init__.py
│
├── data/
│   ├── input/
│   ├── resumes/
│   └── processed/
│
├── tests/
│
├── main.py
└── pyproject.toml

---

## 🛠️ Setup

### 1. Install Python

* Install Python **3.11+**
* Verify:

```bash
python --version
```

---

### 2. Install Poetry (Recommended via pipx)

```bash
python -m pip install pipx
python -m pipx ensurepath
pipx install poetry
```

Verify:

```bash
poetry --version
```

---

### 3. Initialize Project

```bash
poetry init
```

During setup:

* Set Python version to: `>=3.11,<4.0`
* Skip interactive dependency setup

---

### 4. Install Dependencies

```bash
poetry add pandas playwright beautifulsoup4 chromadb sentence-transformers fastapi uvicorn pypdf python-dotenv tqdm loguru tenacity openpyxl
```

---

### 5. Install Playwright Browsers

```bash
poetry run playwright install
```

---

### 6. Run Project

```bash
poetry run python main.py
```

---

## ⚠️ Important Notes

* This project uses Poetry for dependency management and virtual environment isolation  
* Excel reading requires `openpyxl` as an additional dependency 
* Playwright requires browser installation before first run


### ⚠️ Environment Note (Important)

This project uses **Poetry-managed virtual environments**.

All dependencies must be installed using:

```bash
poetry add <package>
```

❗ Do NOT use:

```bash
pip install <package>
```

Packages installed via `pip` may not be available inside the Poetry environment, leading to errors like:

```text
ModuleNotFoundError: No module named 'openpyxl'
```

If such an error occurs:

```bash
poetry add openpyxl
```

To verify installation:

```bash
poetry show openpyxl
```

---

## 🔍 Example Queries
- Find strong product managers in fintech
- Top 5 candidates for AI product roles in Bangalore
- Who has 10+ years experience in consulting

---

## 📈 Future Improvements

- FastAPI search endpoint for external access  ## remove
- Improved prompt understanding using better parsing and intent extraction  ## remove
- Hybrid ranking combining embeddings, metadata, and summary signals  
- UI for easier usage (Streamlit)  
- Scalable ingestion pipeline (batch + controlled parallel processing)  
- Caching mechanisms to improve query performance
- Support for larger datasets beyond initial static input  
- Handle edge cases such as detecting logged-in user profiles (no "Save to PDF" option)
- Detect and handle updates in LinkedIn profiles to refresh stale data
- Deterministic file naming using hash-based identifiers to ensure consistency across reprocessing and scaling scenarios
- Improve robustness of UI interaction by scoping element selection to specific sections (e.g., profile header) instead of global DOM scanning

---

## 💡 Use Case
Built to help quickly identify relevant candidates from a known dataset (e.g., MBA peer network) using natural language queries.

---

## 👤 Author

Priyanshi Agrawal
LinkedIn: https://www.linkedin.com/in/priyanshi2/


Ctrl + Shift + V
Ctrl + K, then V
