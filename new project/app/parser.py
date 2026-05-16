"""HTML parser for extracting content from SAP EarlyWatch Alert reports."""

import logging
import re
from pathlib import Path
from typing import List, Dict, Any

from bs4 import BeautifulSoup

# Configure logging
logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Clean and normalize text by removing extra whitespace.
    
    Args:
        text: Raw text to clean.
        
    Returns:
        Cleaned text with normalized whitespace.
    """
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_image_description(tag) -> str:
    """Extract a readable description for an image tag."""
    alt_text = clean_text(tag.get("alt", ""))
    title_text = clean_text(tag.get("title", ""))
    src = tag.get("src", "")

    if alt_text:
        description = alt_text
    elif title_text:
        description = title_text
    elif src:
        description = f"Image source: {src}"
    else:
        description = "Image"

    if "rating" in description.lower():
        description = f"Rating icon: {description}"

    return description


def parse_html_report(file_path: str) -> List[Dict[str, Any]]:
    """Parse SAP HTML report and extract sections.
    
    Args:
        file_path: Path to the HTML file.
        
    Returns:
        List of section dictionaries with heading, content, and type.
        
    Raises:
        FileNotFoundError: If file doesn't exist.
        Exception: If HTML parsing fails.
    """
    try:
        # Validate file path
        file_path_obj = Path(file_path)
        if not file_path_obj.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        logger.info(f"Parsing HTML report from {file_path}")
        
        # Read file
        with open(file_path, "r", encoding="utf-8") as file:
            html = file.read()
        
        logger.debug(f"Read {len(html)} characters from file")
        
        # Parse HTML
        soup = BeautifulSoup(html, "lxml")
        sections = []
        current_heading = "General"
        
        heading_tags = {"h1", "h2", "h3", "h4", "h5", "h6"}
        text_tags = {"p", "div"}
        block_tags = heading_tags | text_tags | {"table"}

        def is_top_level_block(tag):
            return not any(parent.name in block_tags for parent in tag.parents if parent is not tag)

        for tag in soup.find_all(list(heading_tags | text_tags | {"table", "img"}), recursive=True):
            try:
                if tag.name == "img":
                    description = extract_image_description(tag)
                    if description:
                        sections.append({
                            "heading": current_heading,
                            "content": description,
                            "type": "image"
                        })
                    continue

                if tag.name != "table" and not is_top_level_block(tag):
                    continue

                if tag.name in heading_tags:
                    heading_text = clean_text(tag.get_text())
                    current_heading = heading_text if heading_text else "General"
                    continue

                if tag.name in text_tags:
                    text = clean_text(tag.get_text())
                    if not text or len(text) < 5 or text == ">":
                        continue
                    sections.append({
                        "heading": current_heading,
                        "content": text,
                        "type": "paragraph"
                    })
                    continue

                if tag.name == "table":
                    rows = []
                    for tr in tag.find_all("tr", recursive=True):
                        cols = [
                            clean_text(td.get_text())
                            for td in tr.find_all(["td", "th"], recursive=False)
                        ]
                        if cols:
                            rows.append(" | ".join(cols))
                    if rows:
                        sections.append({
                            "heading": current_heading,
                            "content": "\n".join(rows),
                            "type": "table"
                        })
                    continue
            except Exception as e:
                logger.warning(f"Error processing tag: {str(e)}")
                continue
        
        logger.info(f"Successfully parsed {len(sections)} sections")
        return sections
    
    except FileNotFoundError as e:
        logger.error(f"File not found: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Error parsing HTML report: {str(e)}", exc_info=True)
        raise


if __name__ == "__main__":
    # Configure logging for standalone execution
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    try:
        sections = parse_html_report("data/CPL~ABAP_Critical (Yellow)_EWA.htm")
        print(f"\nTotal Sections: {len(sections)}")
        
        for idx, section in enumerate(sections[:5], 1):
            print(f"\n{'='*50}")
            print(f"Section {idx}")
            print(f"HEADING: {section['heading']}")
            print(f"TYPE: {section['type']}")
            print(f"CONTENT: {section['content'][:200]}...")
    except Exception as e:
        logger.error(f"Failed to parse report: {str(e)}")
