# ZhiSaoTong Assistant 🤖🧹

An intelligent customer service system for robot vacuum cleaners based on RAG and Agent technology.

## About

ZhiSaoTong Assistant is an AI-powered conversational assistant designed for robot vacuum cleaner users. It leverages Large Language Models (LLMs) combined with Retrieval-Augmented Generation (RAG) and Agent frameworks to answer product inquiries, provide usage tips, check weather, generate reports, and more.

## Tech Stack

- **Frontend**: Streamlit
- **LLM**: Tongyi
- **Agent Framework**: LangChain
- **Observation and Evaluation**: LangSmith (LLM call tracking, agent debugging, and evaluation)
- **Vector Database**: ChromaDB
- **Document Loader**: PyPDFLoader
- **Database**: PostgreSQL / SQLite
- **External API**: Amap (Scalable)

## Features

- **RAG Knowledge QA**: Answer questions based on robot vacuum manuals and maintenance guides
- **Tool Calling**: Support weather queries, user location, report generation, and more
- **Dynamic Prompts**: Automatically switch between conversation modes (normal QA / report generation)
- **Multi-turn Dialogue**: Context-aware conversations with memory
- **User Management**: Login, session management, persistent chat history

## Quick Start

### 1. Clone the repo
  git clone https://github.com/blsl237721-hash/zhisaotongkefu.git
  cd zhisaotongkefu

### 2. Install dependencies
  pip install -r requirements.txt

### 3. Set environment variables
  Create a `.env` file in the root directory:
  LLM API
  DEEPSEEK_API_KEY=your_deepseek_api_key
  Database
  DATABASE_URL=your_database_url

### 4. Run the app
## Usage Examples

- **Knowledge QA**: "How do I clean the dust bin of my robot vacuum?"
- **Product Recommendation**: "My home has hardwood floors, which robot vacuum do you recommend?"
