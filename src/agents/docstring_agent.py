from cognee import search, SearchType

class DocstringAgent:
    """
    An agent that generates Google-style docstrings for Python functions using an LLM.
    """

    async def generate_docstring(self, code: str) -> str:
        """
        Generates a Google-style docstring for a Python function using an LLM.

        Args:
            code: A string containing the Python function.

        Returns:
            A Google-style docstring for the function.
        """
        prompt = f"""
Please generate a Google-style docstring for the following Python function.
Make sure to include a short description of the function, a description for each argument, and a description of the return value.

```python
{code}
```
"""

        response = await search(
            query_text=prompt,
            query_type=SearchType.RAG_COMPLETION,
        )

        return response
