import logging
import os
from typing import Dict, Any, List
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from app.vector_store import load_vector_store
from app.prompts import select_prompt_type, get_prompt_template, format_prompt

# Configure logging
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise EnvironmentError(
        "GOOGLE_API_KEY is not set. Create a .env file with GOOGLE_API_KEY=your_api_key "
        "or set it in your environment."
    )

# Initialize vector store and LLM
try:
    vectorstore = load_vector_store()
    logger.info("Vector store loaded successfully")
except Exception as e:
    logger.error(f"Failed to load vector store: {str(e)}", exc_info=True)
    raise

try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=api_key,
        temperature=0.2,
        request_timeout=30
    )
    logger.info("LLM initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize LLM: {str(e)}", exc_info=True)
    raise


def ask_rag(question: str) -> Dict[str, Any]:
    """Answer a question using RAG with advanced Gemini prompting.
    
    Args:
        question: The user's question about the SAP report.
        
    Returns:
        Dictionary with question, answer, sources, and recommendations.
        
    Raises:
        ValueError: If question is empty or invalid.
        Exception: If retrieval or LLM invocation fails.
    """
    if not question or not isinstance(question, str):
        raise ValueError("Question must be a non-empty string")
    
    question = question.strip()
    
    try:
        # Detect analysis type from question
        analysis_type = select_prompt_type(question)
        logger.info(f"Detected analysis type: {analysis_type}")
        
        # Retrieve relevant documents with better search
        logger.debug(f"Searching for similar documents for question: {question[:50]}...")
        docs = vectorstore.similarity_search(question, k=7)
        
        if not docs:
            logger.warning(f"No documents found for question: {question[:50]}...")
            return {
                "question": question,
                "answer": "Not found in the SAP EarlyWatch Alert report provided.",
                "sources": [],
                "analysis_type": analysis_type,
                "recommendation": "Please check if the report contains relevant information about your query."
            }
        
        # Preserve retrieval order and build context from most relevant documents
        retrieved_docs = docs
        
        # Build rich context with metadata
        context_parts = []
        for idx, doc in enumerate(retrieved_docs, 1):
            severity = doc.metadata.get('severity', 'N/A')
            severity_conf = doc.metadata.get('severity_confidence', 0)
            topics = doc.metadata.get('topics', ['GENERAL'])
            if isinstance(topics, str):
                topics = [topics]
            
            context_parts.append(
                f"""[SOURCE {idx}]
Heading: {doc.metadata.get('heading', 'Unknown')}
Severity: {severity} (confidence: {severity_conf:.1%})
Topics: {', '.join(topics)}
Type: {doc.metadata.get('type', 'Unknown')}

Content:
{doc.page_content}
---"""
            )
        
        context = "\n\n".join(context_parts)
        
        # Get appropriate prompt template based on analysis type
        prompt_template = get_prompt_template(analysis_type)
        prompt = format_prompt(prompt_template, question, context)
        
        logger.debug(f"Using {analysis_type} prompt template")
        
        # Invoke LLM with advanced prompting
        logger.debug("Invoking Gemini for answer generation")
        response = llm.invoke(prompt)
        
        # Extract source information
        sources = []
        for doc in retrieved_docs:
            topics = doc.metadata.get('topics', ['GENERAL'])
            if isinstance(topics, str):
                topics = [topics]
            
            source_info = {
                "heading": doc.metadata.get("heading", "Unknown"),
                "severity": doc.metadata.get("severity", "N/A"),
                "severity_confidence": doc.metadata.get("severity_confidence", 0),
                "topics": topics,
                "type": doc.metadata.get("type", "Unknown"),
                "chunk_id": doc.metadata.get("chunk_id")
            }
            sources.append(source_info)
        
        result = {
            "question": question,
            "answer": response.content,
            "sources": sources,
            "source_count": len(docs),
            "analysis_type": analysis_type,
            "recommendation": get_analysis_recommendation(analysis_type)
        }
        
        logger.info(f"Successfully answered question using {analysis_type} analysis with {len(docs)} sources")
        return result
        
    except Exception as e:
        logger.error(f"Error in ask_rag: {str(e)}", exc_info=True)
        raise


def get_analysis_recommendation(analysis_type: str) -> str:
    """Get context-specific recommendations based on analysis type.
    
    Args:
        analysis_type: Type of analysis performed.
        
    Returns:
        Appropriate recommendation message.
    """
    recommendations = {
        "system_overview": "Document these system details for future reference and baseline comparisons.",
        "performance": "Implement recommended optimizations and monitor performance metrics weekly.",
        "capacity": "Plan infrastructure expansion based on the provided growth projections.",
        "critical": "Escalate to SAP BASIS team and follow the recommended implementation timeline.",
        "security": "Address security vulnerabilities immediately, prioritizing Red-flagged items.",
        "database": "Schedule database maintenance and implement suggested optimizations during maintenance window.",
        "trend": "Compare with previous reports to track effectiveness of implemented changes.",
        "recommendation": "Prioritize actions based on effort and business impact. Start with quick wins.",
        "executive": "Share findings with stakeholders and align on implementation priorities.",
        "technical": "Use these technical details with your system administrator for implementation."
    }
    return recommendations.get(analysis_type, "Review findings and take appropriate action based on your environment.")