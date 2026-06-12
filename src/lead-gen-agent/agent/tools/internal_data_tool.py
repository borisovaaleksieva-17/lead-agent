import logging
import re
import os  # <-- ADD THIS IMPORT

logger = logging.getLogger(__name__)


def load_and_chunk_knowledge(file_path: str) -> list[str]:
    """Reads a text file and splits it into chunks based on paragraphs."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            full_text = f.read()
    except FileNotFoundError:
        logger.error(f"Knowledge base file not found at: {file_path}")
        return []

    # Split the text by one or more blank lines (paragraphs)
    chunks = re.split(r'\n\s*\n', full_text)

    # Filter out any empty chunks that might result from the split
    detailed_chunks = [chunk.strip() for chunk in chunks if chunk.strip()]

    logger.info(f"Loaded and processed {len(detailed_chunks)} detailed chunks from {file_path}")
    return detailed_chunks


class InternalDataTool:
    """A tool to query a local knowledge base."""

    def __init__(self, knowledge_base: list[str]):
        """Initializes the tool with a knowledge base."""
        self._knowledge_base = [doc.lower() for doc in knowledge_base]
        self._original_docs = knowledge_base

    def search(self, query: str) -> list[str]:
        """Performs a simple keyword search over the knowledge base."""
        logger.info(f"Searching internal data for query: '{query}'")
        query_words = set(query.lower().split())

        results = []
        for i, doc in enumerate(self._knowledge_base):
            if any(word in doc for word in query_words if len(word) > 2):
                results.append(self._original_docs[i])

        if not results:
            return ["No relevant information found in the internal knowledge base."]

        return results


# --- Create an importable instance of the tool ---

# --- THIS IS THE CORRECTED SECTION ---
# Get the directory where this script (internal_data_tool.py) is located.
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build a reliable path to the project's root folder (which is two levels up from /tools/agent/).
project_root = os.path.join(script_dir, '..', '..')

# Now, build the full path to the knowledge file.
knowledge_file_path = os.path.join(project_root, 'sample_knowledge.txt')
# --- END OF CORRECTION ---

# Load all detailed chunks using the new, reliable path.
all_chunks = load_and_chunk_knowledge(knowledge_file_path)

# Create an instance of our tool class with the loaded knowledge.
internal_data_tool_instance = InternalDataTool(knowledge_base=all_chunks)

# The agent needs a callable function, so we make the 'search' method directly available.
internal_data_tool = internal_data_tool_instance.search