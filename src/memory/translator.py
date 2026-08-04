from typing import Any
from src.memory.interfaces import NLTranslator

class DefaultNLTranslator(NLTranslator):
    """
    Default implementation of NLTranslator to project raw storage schemas
    into human/LLM-readable text, easing the transition from binary to natural language states.
    """
    def translate_to_nl(self, data: Any) -> str:
        if isinstance(data, dict):
            # Attempt to handle a memory dictionary format
            if 'content' in data:
                text = f"Memory ID: {data.get('id', 'Unknown')}\n"
                text += f"Content: {data['content']}\n"

                metadata = data.get('metadata', {})
                if metadata:
                    tags = metadata.get('tags', 'none')
                    timestamp = metadata.get('timestamp', 'unknown')
                    text += f"Tags: {tags}\n"
                    text += f"Created At: {timestamp}\n"

                if 'similarity' in data:
                    text += f"Relevance Score: {data['similarity']:.4f}\n"

                return text.strip()
            else:
                # Generic dictionary handling
                return "\n".join(f"{k}: {v}" for k, v in data.items())

        elif isinstance(data, list):
            # Handle a list of memories
            if all(isinstance(item, dict) for item in data):
                return "\n---\n".join(self.translate_to_nl(item) for item in data)
            return ", ".join(str(item) for item in data)

        elif isinstance(data, str):
            return data

        else:
            return str(data)
