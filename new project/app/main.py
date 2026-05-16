import logging
from pathlib import Path
from app.parser import parse_html_report
from app.chunker import create_chunks
from app.vector_store import build_vector_store

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def resolve_report_file(report_path: str | None = None) -> Path:
    """Resolve the SAP HTML report path to build the vector store."""
    if report_path:
        candidate = Path(report_path)
        if candidate.exists():
            return candidate
        raise FileNotFoundError(f"Report file not found: {candidate}")

    data_dir = Path("data")
    if not data_dir.exists():
        raise FileNotFoundError(f"Data directory not found: {data_dir}")

    html_files = list(data_dir.glob("*.htm")) + list(data_dir.glob("*.html"))
    if not html_files:
        raise FileNotFoundError(f"No HTML report file found in {data_dir}")

    return max(html_files, key=lambda path: path.stat().st_mtime)


def main(report_path: str | None = None) -> None:
    """Build vector store from SAP HTML report."""
    try:
        data_file = resolve_report_file(report_path)
        logger.info(f"Using report file: {data_file}")
        
        # Parse SAP HTML report
        sections = parse_html_report(str(data_file))
        logger.info(f"Parsed {len(sections)} sections")
        
        # Create chunks
        chunks = create_chunks(sections)
        logger.info(f"Created {len(chunks)} chunks")
        
        if not chunks:
            logger.warning("No chunks created from sections")
            return
        
        # Build FAISS vector database
        _ = build_vector_store(chunks)
        logger.info("Vector Store Created Successfully!")
        
    except Exception as e:
        logger.error(f"Error building vector store: {str(e)}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
