import os
import pathlib
import sys
import asyncio

# Add the src directory to the Python path
sys.path.append(str(pathlib.Path(__file__).parent.parent.resolve()))

from agents.docstring_agent import DocstringAgent
from cognee import config
from cognee.modules.engine.operations.setup import setup

async def main():
    """
    This pipeline demonstrates how to use the DocstringAgent to generate
    a docstring for a Python function.
    """
    # Create an instance of the DocstringAgent
    agent = DocstringAgent()

    # Read the example code from the file
    example_code_path = str(
        pathlib.Path(
            os.path.join(pathlib.Path(__file__).parent.parent, "data/example_code.py")
        ).resolve()
    )
    with open(example_code_path, "r") as f:
        example_code = f.read()

    # Generate the docstring
    docstring = await agent.generate_docstring(example_code)

    # Print the original code and the generated docstring
    print("Original Code:")
    print(example_code)
    print("\nGenerated Docstring:")
    print(docstring)

if __name__ == "__main__":
    # We need to set up the LLM provider for this to work.
    # The user should have a .env file with the following variables:
    # LLM_PROVIDER="openai"
    # LLM_MODEL="gpt-4o-mini"
    # LLM_API_KEY="..."
    # For this example, I will assume the user has set up the .env file.
    # I will add a check for the .env file and print a message if it's not found.
    if not os.path.exists(".env"):
        print("Error: .env file not found.")
        print("Please create a .env file with your LLM provider configuration.")
        sys.exit(1)

    data_directory_path = str(
        pathlib.Path(
            os.path.join(pathlib.Path(__file__).parent, ".data_storage")
        ).resolve()
    )
    # Set up the data directory. Cognee will store files here.
    config.data_root_directory(data_directory_path)

    cognee_directory_path = str(
        pathlib.Path(
            os.path.join(pathlib.Path(__file__).parent, ".cognee_system")
        ).resolve()
    )
    # Set up the Cognee system directory. Cognee will store system files and databases here.
    config.system_root_directory(cognee_directory_path)

    async def run():
        await setup()
        await main()

    asyncio.run(run())
