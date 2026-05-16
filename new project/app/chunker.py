"""Chunking logic for splitting and processing document sections."""

import logging
import uuid
from typing import List, Dict, Any

# Configure logging
logger = logging.getLogger(__name__)

# Topic and severity detection patterns for Gemini context
SEVERITY_PATTERNS = {
    "RED": ["red rating", "critical", "error", "failed", "failure", "crash", "down", "severe"],
    "YELLOW": ["yellow rating", "warning", "high", "alert", "issue", "problem", "attention"],
    "GREEN": ["green rating", "ok", "normal", "optimal", "healthy"]
}

TOPIC_PATTERNS = {
    "SAP_HANA": ["hana", "column store", "row store", "in-memory", "multitenant"],
    "SECURITY": ["authorization", "user", "role", "permission", "access", "ssl", "encryption", "certificate"],
    "ABAP": ["dump", "abap", "program", "runtime", "syntax", "cobol"],
    "MEMORY": ["memory", "ram", "heap", "swap", "buffer", "paging"],
    "PERFORMANCE": ["performance", "response time", "throughput", "latency", "slow", "timeout"],
    "BATCH_JOB": ["background job", "batch", "job", "scheduler", "scheduled"],
    "DATABASE": ["database", "db", "sql", "index", "query", "table space"],
    "NETWORK": ["network", "connectivity", "rfc", "gateway", "communication"],
}

# Minimum content length to create a chunk
MIN_CONTENT_LENGTH = 30
# Maximum chunk size for better Gemini processing
MAX_CHUNK_SIZE = 2000


def detect_severity(text: str) -> tuple:
    """Detect severity level from text with confidence score.
    
    Args:
        text: Text to analyze.
        
    Returns:
        Tuple of (severity level, confidence score 0-1).
    """
    text_lower = text.lower()
    severity_scores = {}
    
    # Check each severity level and count matches
    for severity, patterns in SEVERITY_PATTERNS.items():
        matches = sum(1 for pattern in patterns if pattern in text_lower)
        if matches > 0 and patterns:
            severity_scores[severity] = matches / len(patterns)
    
    if severity_scores:
        best_severity = max(severity_scores, key=severity_scores.get)
        confidence = min(severity_scores[best_severity], 1.0)
        return best_severity, confidence
    
    return "GREEN", 0.3


def detect_topic(text: str) -> list:
    """Detect all relevant topics from text (can have multiple).
    
    Args:
        text: Text to analyze.
        
    Returns:
        List of detected topics or ["GENERAL"] if no match.
    """
    text_lower = text.lower()
    detected_topics = []
    
    # Check all topics and find matches
    for topic, patterns in TOPIC_PATTERNS.items():
        if any(pattern in text_lower for pattern in patterns):
            detected_topics.append(topic)
    
    return detected_topics if detected_topics else ["GENERAL"]


def estimate_tokens(text: str) -> int:
    """Estimate token count using word-based approximation.
    
    Args:
        text: Text to estimate tokens for.
        
    Returns:
        Estimated token count (approximate).
    """
    # Rough approximation: 1 word ≈ 1.3 tokens
    word_count = len(text.split())
    return int(word_count * 1.3)


def create_chunks(sections: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Create chunks from document sections with enhanced metadata for Gemini.
    
    Args:
        sections: List of section dictionaries with content and metadata.
        
    Returns:
        List of chunk dictionaries with enriched metadata for better Gemini processing.
    """
    if not sections:
        logger.warning("No sections provided to create chunks")
        return []
    
    chunks = []
    skipped_count = 0
    
    for idx, section in enumerate(sections):
        try:
            content = section.get("content", "").strip()
            
            # Skip empty or too-short sections, but preserve image metadata
            if len(content) < MIN_CONTENT_LENGTH:
                if section.get("type") == "image" and content:
                    pass
                else:
                    skipped_count += 1
                    continue
            
            # For large chunks, consider splitting
            if len(content) > MAX_CHUNK_SIZE:
                if section.get("type") == "table":
                    rows = [line for line in content.splitlines() if line.strip()]
                    current_rows = []
                    for row in rows:
                        current_rows.append(row)
                        row_group = "\n".join(current_rows)
                        if len(row_group) >= MAX_CHUNK_SIZE or len(current_rows) >= 8:
                            severity, severity_conf = detect_severity(row_group)
                            topics = detect_topic(row_group)
                            chunk = {
                                "chunk_id": str(uuid.uuid4()),
                                "heading": section.get("heading", "Unknown"),
                                "type": section.get("type", "table"),
                                "severity": severity,
                                "severity_confidence": severity_conf,
                                "topics": topics,
                                "content": row_group,
                                "tokens": estimate_tokens(row_group)
                            }
                            chunks.append(chunk)
                            current_rows = []
                    if current_rows:
                        row_group = "\n".join(current_rows)
                        severity, severity_conf = detect_severity(row_group)
                        topics = detect_topic(row_group)
                        chunk = {
                            "chunk_id": str(uuid.uuid4()),
                            "heading": section.get("heading", "Unknown"),
                            "type": section.get("type", "table"),
                            "severity": severity,
                            "severity_confidence": severity_conf,
                            "topics": topics,
                            "content": row_group,
                            "tokens": estimate_tokens(row_group)
                        }
                        chunks.append(chunk)
                else:
                    # Split into sentences at major breaks
                    sentences = [s.strip() for s in content.split(".") if s.strip()]
                    for i in range(0, len(sentences), 5):
                        sentence_group = ".".join(sentences[i:i+5]) + "."
                        if len(sentence_group) >= MIN_CONTENT_LENGTH:
                            severity, severity_conf = detect_severity(sentence_group)
                            topics = detect_topic(sentence_group)
                            chunk = {
                                "chunk_id": str(uuid.uuid4()),
                                "heading": section.get("heading", "Unknown"),
                                "type": section.get("type", "paragraph"),
                                "severity": severity,
                                "severity_confidence": severity_conf,
                                "topics": topics,
                                "content": sentence_group,
                                "tokens": estimate_tokens(sentence_group)
                            }
                            chunks.append(chunk)
            else:
                severity, severity_conf = detect_severity(content)
                topics = detect_topic(content)
                chunk = {
                    "chunk_id": str(uuid.uuid4()),
                    "heading": section.get("heading", "Unknown"),
                    "type": section.get("type", "paragraph"),
                    "severity": severity,
                    "severity_confidence": severity_conf,
                    "topics": topics,
                    "content": content,
                    "tokens": estimate_tokens(content)
                }
                chunks.append(chunk)
            
        except Exception as e:
            logger.error(f"Error processing section {idx}: {str(e)}")
            continue
    
    logger.info(f"Created {len(chunks)} chunks from {len(sections)} sections "
                f"(skipped {skipped_count} short sections)")
    return chunks