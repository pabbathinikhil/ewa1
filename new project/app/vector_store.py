import logging
from pathlib import Path
from typing import List, Dict, Any

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.schema import Document

# Configure logging
logger = logging.getLogger(__name__)

# Constants
VECTORSTORE_PATH = Path("vectorstore")
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def build_vector_store(chunks: List[Dict[str, Any]]) -> FAISS:
    """Build a FAISS vector store from chunks.
    
    Args:
        chunks: List of chunk dictionaries with content and metadata.
        
    Returns:
        FAISS vector store instance.
        
    Raises:
        ValueError: If chunks list is empty.
        Exception: If vector store creation fails.
    """
    if not chunks:
        raise ValueError("Chunks list cannot be empty")
    
    try:
        logger.info(f"Building vector store from {len(chunks)} chunks")
        
        # Create documents from chunks
        documents = []
        for chunk in chunks:
            doc = Document(
                page_content=chunk["content"],
                metadata={
                    "chunk_id": chunk["chunk_id"],
                    "heading": chunk["heading"],
                    "severity": chunk["severity"],
                    "severity_confidence": chunk.get("severity_confidence", 0.5),
                    "topics": chunk.get("topics", ["GENERAL"]),
                    "type": chunk["type"]
                }
            )
            documents.append(doc)
        
        logger.debug(f"Created {len(documents)} document objects")
        
        # Initialize embeddings
        logger.info(f"Loading embeddings model: {EMBEDDING_MODEL}")
        embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        
        # Create FAISS vector store
        logger.info("Creating FAISS vector store")
        vectorstore = FAISS.from_documents(documents, embeddings)
        
        # Save vector store
        logger.info(f"Saving vector store to {VECTORSTORE_PATH}")
        vectorstore.save_local(str(VECTORSTORE_PATH))
        
        logger.info("FAISS Vector DB saved successfully!")
        return vectorstore
        
    except Exception as e:
        logger.error(f"Failed to build vector store: {str(e)}", exc_info=True)
        raise


def load_vector_store() -> FAISS:
    """Load an existing FAISS vector store.
    
    Returns:
        FAISS vector store instance.
        
    Raises:
        FileNotFoundError: If vector store directory doesn't exist.
        Exception: If vector store loading fails.
    """
    try:
        if not VECTORSTORE_PATH.exists():
            raise FileNotFoundError(
                f"Vector store not found at {VECTORSTORE_PATH}. "
                f"Please run main.py first to build the vector store."
            )
        
        logger.info(f"Loading vector store from {VECTORSTORE_PATH}")
        
        # Initialize embeddings
        embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        
        # Load FAISS vector store
        vectorstore = FAISS.load_local(
            str(VECTORSTORE_PATH),
            embeddings,
            allow_dangerous_deserialization=True
        )
        
        logger.info("Vector store loaded successfully")
        return vectorstore
        
    except FileNotFoundError as e:
        logger.error(f"Vector store not found: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Failed to load vector store: {str(e)}", exc_info=True)
        raise