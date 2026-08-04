import pytest
from src.memory.translator import DefaultNLTranslator

def test_default_nl_translator_dict():
    translator = DefaultNLTranslator()
    data = {
        'id': '123',
        'content': 'Test memory',
        'similarity': 0.95,
        'metadata': {
            'tags': 'test, memory',
            'timestamp': '2023-01-01'
        }
    }

    result = translator.translate_to_nl(data)
    assert "Memory ID: 123" in result
    assert "Content: Test memory" in result
    assert "Tags: test, memory" in result
    assert "Created At: 2023-01-01" in result
    assert "Relevance Score: 0.9500" in result

def test_default_nl_translator_list():
    translator = DefaultNLTranslator()
    data = [
        {'id': '1', 'content': 'First'},
        {'id': '2', 'content': 'Second'}
    ]

    result = translator.translate_to_nl(data)
    assert "Memory ID: 1" in result
    assert "Content: First" in result
    assert "---" in result
    assert "Memory ID: 2" in result
    assert "Content: Second" in result
