import asyncio
import unittest
from unittest.mock import patch, AsyncMock

import sys
import pathlib

# Add the src directory to the Python path
sys.path.append(str(pathlib.Path(__file__).parent.parent.parent.resolve()))

from src.agents.docstring_agent import DocstringAgent
from cognee import SearchType

class TestDocstringAgent(unittest.IsolatedAsyncioTestCase):
    async def test_generate_docstring(self):
        # Arrange
        agent = DocstringAgent()
        code = "def add(a, b):\n    return a + b"
        expected_docstring = "This is a generated docstring."

        with patch("src.agents.docstring_agent.search", new_callable=AsyncMock) as mock_search:
            mock_search.return_value = expected_docstring

            # Act
            generated_docstring = await agent.generate_docstring(code)

            # Assert
            self.assertEqual(generated_docstring, expected_docstring)

            expected_prompt = f"""
Please generate a Google-style docstring for the following Python function.
Make sure to include a short description of the function, a description for each argument, and a description of the return value.

```python
{code}
```
"""
            mock_search.assert_called_once_with(
                query_text=expected_prompt,
                query_type=SearchType.RAG_COMPLETION,
            )

if __name__ == '__main__':
    unittest.main()
