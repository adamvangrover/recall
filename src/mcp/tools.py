import os
from src.core.services import search_memory, add_memory, link_memories as link_memories_service, get_related_memories as get_related_memories_service, optimize_memory_storage as optimize_memory_storage_service

def search_recall_memory(query: str, limit: int = 5) -> list[dict]:
    """
    Searches the Total Recall memory for relevant information.
    """
    results = search_memory(query)
    # Filter or format if necessary, but services returns list[dict]
    return results[:limit]

def save_recall_memory(content: str) -> str:
    """
    Saves a new memory to the Total Recall system.
    """
    return add_memory(content)

def link_memories(source_id: str, target_id: str, relation: str = "related_to") -> bool:
    """
    Links two memories explicitly.
    """
    return link_memories_service(source_id, target_id, relation)

def get_related_memories(memory_id: str) -> list[dict]:
    """
    Gets memories related to the specified memory ID.
    """
    return get_related_memories_service(memory_id)

def optimize_memory_storage(days_inactive: int = 30) -> dict:
    """
    Scans memory for storage optimization opportunities.
    """
    return optimize_memory_storage_service(days_inactive)

def update_memory_file(filepath: str, content: str) -> bool:
    """
    Updates or creates a neuro-symbolic memory file (e.g., @current_context.md, @adr_log.md, or files in docs/memory/).
    This is used by the LLM to autonomously consolidate its memory and maintain contextual state.
    """
    allowed_files = ["@current_context.md", "@adr_log.md", "@system_architecture.md"]

    # Ensure filepath is safe and allowed
    # It must be either an allowed root file or strictly within docs/memory/
    abs_filepath = os.path.abspath(filepath)
    abs_docs_memory = os.path.abspath("docs/memory") + os.sep

    is_allowed_root = filepath in allowed_files
    is_in_docs = abs_filepath.startswith(abs_docs_memory)

    if not (is_allowed_root or is_in_docs):
        print(f"Access denied: Cannot update file {filepath} via memory consolidation tool.")
        return False

    try:
        # Create directories if needed for docs/memory/
        if is_in_docs:
            os.makedirs(os.path.dirname(abs_filepath), exist_ok=True)

        with open(abs_filepath, 'w') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error updating memory file {filepath}: {e}")
        return False
