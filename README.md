# Advanced RAG Application

A modern, full-stack Retrieval-Augmented Generation (RAG) application built with Flask, LangChain, and Chromadb. Upload documents, ask questions, and get intelligent responses powered by OpenAI embeddings and LLMs with a beautiful, responsive UI featuring dark/light theme support and real-time progress indicators.

## Features

- **📄 Document Upload**: Support for PDF and TXT files with automatic chunking and embedding
- **🔍 Semantic Search**: Vector similarity search powered by Chromadb and OpenAI embeddings
- **💬 Intelligent Q&A**: LLM-powered responses grounded in uploaded documents
- **🌓 Dark/Light Theme**: Persistent theme toggle with system preference detection
- **⚡ Real-time Progress**: Animated progress bars for document uploads and query processing
- **🎨 Premium UI**: Modern glassmorphic design with smooth animations and responsive layout
- **☁️ Cloud Storage**: Optional S3 integration for document persistence
- **🐳 Docker Ready**: Containerized deployment configuration included

## Tech Stack

- **Backend**: Flask 2.3.3, Python 3.12
- **RAG Framework**: LangChain 0.0.267
- **Vector Database**: Chromadb 1.5.2
- **Embeddings**: OpenAI API (Legacy)
- **LLM**: OpenAI GPT models
- **Document Processing**: PyPDF 3.9.0, Unstructured 0.10.30
- **Cloud Storage**: Boto3 1.28.0 (AWS S3)
- **Frontend**: Vanilla JavaScript, CSS3 with custom properties

## Requirements

- Python 3.12 or higher
- pip (Python package manager)
- OpenAI API key
- (Optional) AWS S3 credentials for cloud storage

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Advanced RAG
```

### 2. Create Virtual Environment

```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Flask Configuration (optional)
FLASK_ENV=development
FLASK_HOST=127.0.0.1
FLASK_PORT=5000

# AWS S3 Configuration (optional)
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_S3_BUCKET_NAME=your_bucket_name
```

**Important**: Never commit your `.env` file. It's already listed in `.gitignore`.

## Running Locally

### Development Mode

```bash
python -m app.main
```

The application will start on `http://127.0.0.1:5000` (or the next available port if 5000 is in use).

### Features

1. **Upload Documents**
   - Click the upload area or drag & drop PDF/TXT files
   - Watch the progress bar as documents are processed and embedded
   - Chunks are stored in the local Chromadb vector database

2. **Ask Questions**
   - Type your question in the query box
   - The app searches for relevant document sections
   - OpenAI LLM generates an answer grounded in your documents
   - Real-time progress indicator shows search and response generation status

3. **Theme Toggle**
   - Click the theme button (sun/moon icon) in the top-right
   - Your preference persists across sessions
   - System dark mode preference is detected automatically

## Docker Deployment

### Build Docker Image

```bash
docker build -t advanced-rag:latest .
```

### Run Container

```bash
docker run -p 5000:5000 \
  -e OPENAI_API_KEY=your_openai_api_key_here \
  -e FLASK_HOST=0.0.0.0 \
  advanced-rag:latest
```

The application will be available at `http://localhost:5000`.

### Docker Compose (Optional)

```bash
docker-compose up
```

## Project Structure

```
Advanced RAG/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuration settings
│   ├── main.py                # Flask app entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── vector_store.py    # Chromadb vector store interface
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py     # LLM response generation
│   │   └── storage_service.py # S3 file storage
│   ├── static/
│   │   └── style.css          # Application styles with theme support
│   └── templates/
│       └── index.html         # Single-page UI
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Container configuration
├── .gitignore                 # Git ignore rules
├── .env.example              # Environment template
└── README.md                 # This file
```

## API Endpoints

### Upload Document
**POST** `/upload`

- **Request**: Multipart form data with file field
- **Response**: JSON with chunk count and success status
- **Example**:
  ```bash
  curl -X POST -F "file=@document.pdf" http://localhost:5000/upload
  ```

### Query Documents
**POST** `/query`

- **Request**: JSON with `{"question": "your question here"}`
- **Response**: JSON with `{"answer": "...", "sources": [...]}`
- **Example**:
  ```bash
  curl -X POST -H "Content-Type: application/json" \
    -d '{"question": "What is RAG?"}' \
    http://localhost:5000/query
  ```

### Home Page
**GET** `/`

- Returns the main UI

## Development Tips

### Clearing Vector Database

The vector database is stored locally. To reset it:

```bash
rm -rf vector_db/    # macOS/Linux
rmdir /s vector_db   # Windows
```

Then upload your documents again.

### Debugging

- Check Flask logs for detailed error messages
- Browser console (F12) shows frontend errors
- Verify your OpenAI API key is valid and has sufficient credits
- Ensure PDF files are text-extractable (image-only PDFs won't work)

### Performance Optimization

- Adjust `chunk_size` and `chunk_overlap` in `app/main.py` for different document types
- Use larger chunks for dense technical documents
- Use smaller chunks for shorter, diverse content

## Common Issues

### "Import flask could not be resolved"
Ensure your VS Code Python interpreter is set to `.venv/Scripts/python.exe` (Windows) or `.venv/bin/python` (macOS/Linux).

### "Access is denied" during file cleanup
This is a Windows-specific issue now fixed in the latest version. Upgrade to the latest code.

### OPENAI_API_KEY not found
1. Create `.env` file with your API key
2. Restart the Flask application
3. Check that `.env` is in the project root, not in `app/`

### Vector store initialization error
Ensure Chromadb 1.5.2 is installed. Run `pip install chromadb==1.5.2 --force-reinstall`

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Support

For issues, questions, or suggestions:
- Open a GitHub issue
- Check the troubleshooting section above
- Review Flask/LangChain documentation

## Roadmap

- [ ] Support for more document formats (DOCX, PPT)
- [ ] Hybrid search (text + semantic)
- [ ] Multi-language support
- [ ] Chat history persistence
- [ ] Custom LLM model selection
- [ ] Fine-tuning on custom data
- [ ] Batch document processing

---

Built with ❤️ using Flask, LangChain, and OpenAI
