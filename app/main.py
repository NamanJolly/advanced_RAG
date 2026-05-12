from flask import Flask, request, render_template, jsonify
from models.vector_store import VectorStore
from services.storage_service import S3Storage
from services.llm_service import LLMService
from config import Config
import os
import socket
import shutil
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import tempfile
import logging

app=Flask(__name__)
vector_store=VectorStore(Config.VECTOR_DB_PATH)
storage_service=S3Storage()
llm_service=LLMService(vector_store)

@app.route('/')
def index():
    return render_template('index.html')

logging.basicConfig(level=logging.DEBUG)
logger=logging.getLogger(__name__)
logging.getLogger("urllib3").setLevel(logging.WARNING)


def find_available_port(host, start_port, max_attempts=25):
    """Find an available TCP port starting from start_port."""
    for candidate in range(start_port, start_port + max_attempts):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, candidate))
                return candidate
            except OSError:
                continue
    return None

def process_document(file):
    """Process document based on file type and return text chunks"""
    temp_dir=tempfile.mkdtemp()
    temp_path=os.path.join(temp_dir, file.filename)
    try:
        file.save(temp_path)
        
        if file.filename.endswith('.pdf'):
            loader=PyPDFLoader(temp_path)
            documents=loader.load()
            
        elif file.filename.endswith('.txt'):
            loader=TextLoader(temp_path)
            documents=loader.load()
            
        else:
            raise ValueError("Unsupported file type")
        
        text_splitter=RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200
            )
        text_chunks = text_splitter.split_documents(documents)
        
        return text_chunks
    finally:
        # On Windows, PDF/text loaders can keep file handles briefly.
        # Remove the whole temp tree safely and ignore transient cleanup errors.
        shutil.rmtree(temp_dir, ignore_errors=True)

@app.route('/upload', methods=['POST'])
def upload_document():
    try:
        logger.debug("Upload endpoint called")
        
        if 'file' not in request.files:
            logger.warning("No file in request")
            return jsonify({'error': 'No file provided'}), 400
        
        file=request.files['file']
        
        if file.filename == '':
            logger.warning("Empty filename")
            return jsonify({'error': 'No selected file'}), 400
        
        if not file.filename.endswith(('.pdf', '.txt')):
            logger.warning("Unsupported file type: %s", file.filename)
            return jsonify({'error': 'Unsupported file type'}), 400
        
        logger.debug(f"Processing file: {file.filename}")
        
        try:
            text_chunks=process_document(file)
            logger.debug(f"Document processed into {len(text_chunks)} chunks")
            
        except Exception as e:
            logger.error("Error processing document: %s", str(e))
            return jsonify({'error': 'Error processing document'}), 500
        
        try:
            file.seek(0)
            storage_service.upload_file(file, file.filename)
            logger.debug(f"File {file.filename} uploaded to S3")
            
        except Exception as e:
            logger.error("Error uploading file to S3: %s", str(e))
            return jsonify({'error': 'Error uploading to S3'}), 500
        
        try:
            vector_store.add_documents(text_chunks)
            logger.debug("Documents added to vector store")
            
        except Exception as e:
            logger.error("Error adding documents to vector store: %s", str(e))
            return jsonify({'error': 'Error adding to vector store'}), 500
        
        return jsonify({'message': 'Document uploaded and processed successfully',
                        'chunks_processed': len(text_chunks)
                        })
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500
    
@app.route('/query', methods=['POST'])
def query():
    data = request.json
    if 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400
    
    try:
        response = llm_service.get_response(data['question'])
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    requested_port = int(os.getenv('FLASK_PORT', '5000'))
    selected_port = find_available_port(host, requested_port)

    if selected_port is None:
        raise RuntimeError(
            f"Could not find an open port on {host} starting from {requested_port}."
        )

    if selected_port != requested_port:
        logger.warning(
            "Port %s unavailable on %s; using port %s instead.",
            requested_port,
            host,
            selected_port,
        )

    app.run(host=host, port=selected_port, debug=True)