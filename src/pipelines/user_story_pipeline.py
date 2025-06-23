import sys
import os

# Adjust the Python path to include the project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.agents.user_story_agent import UserStoryAgent

def main():
    """
    Demonstrates the UserStoryAgent functionality.
    """
    agent = UserStoryAgent()
    feature_description = "a new login system"
    user_stories = agent.define_user_stories(feature_description)

    print(f"Feature: {feature_description}")
    print("User Stories:")
    for story in user_stories:
        print(f"- {story}")

if __name__ == "__main__":
    main()
