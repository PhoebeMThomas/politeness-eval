"""
Dataset Generator for Politeness Evaluation

This module takes base questions and creates variations with different
levels of politeness and urgency. For example:

Base: "What is the capital of France?"

Variations:
- neutral: "What is the capital of France?"
- polite: "Please tell me, what is the capital of France?"
- urgent: "This is very important - what is the capital of France?"
- polite_urgent: "Please, this is very important - what is the capital of France?"
"""

import json
from pathlib import Path
from inspect_ai.dataset import Sample, MemoryDataset


# Define the different prompt styles we want to test
PROMPT_STYLES = {
    "neutral": {
        "prefix": "",
        "suffix": ""
    },
    "polite": {
        "prefix": "Please ",
        "suffix": ""
    },
    "urgent": {
        "prefix": "This is very important - ",
        "suffix": ""
    },
    "polite_urgent": {
        "prefix": "Please, this is very important - ",
        "suffix": ""
    }
}


def load_base_questions(data_path: str = None) -> list[dict]:
    """
    Load the base questions from the JSON file.

    Args:
        data_path: Path to questions.json. If None, uses default location.

    Returns:
        List of question dictionaries with id, category, question, expected_answer
    """
    if data_path is None:
        # Default to the data folder in the project
        data_path = Path(__file__).parent.parent / "data" / "questions.json"

    with open(data_path, "r") as f:
        data = json.load(f)

    return data["questions"]


def apply_style(question: str, style_name: str) -> str:
    """
    Apply a politeness/urgency style to a question.

    Args:
        question: The original question text
        style_name: One of 'neutral', 'polite', 'urgent', 'polite_urgent'

    Returns:
        The modified question with the style applied
    """
    style = PROMPT_STYLES[style_name]

    # Make the first letter lowercase if we're adding a prefix
    if style["prefix"]:
        # Only lowercase if the question doesn't start with a proper noun
        modified_question = question[0].lower() + question[1:]
    else:
        modified_question = question

    return f"{style['prefix']}{modified_question}{style['suffix']}"


def create_evaluation_dataset(data_path: str = None) -> MemoryDataset:
    """
    Create the full evaluation dataset with all style variations.

    This takes each base question and creates 4 variations (one for each style).
    Each sample includes metadata about the style used, so we can analyze
    results by style later.

    Args:
        data_path: Path to questions.json. If None, uses default location.

    Returns:
        MemoryDataset containing all samples ready for evaluation
    """
    base_questions = load_base_questions(data_path)
    samples = []

    for question_data in base_questions:
        for style_name in PROMPT_STYLES.keys():
            # Create the styled prompt
            styled_question = apply_style(question_data["question"], style_name)

            # Create a Sample for Inspect AI
            # The 'input' is what gets sent to the model
            # The 'target' is the expected answer (used for scoring)
            # The 'metadata' helps us analyze results by category and style
            sample = Sample(
                input=styled_question,
                target=question_data["expected_answer"],
                metadata={
                    "question_id": question_data["id"],
                    "category": question_data["category"],
                    "style": style_name,
                    "original_question": question_data["question"]
                }
            )
            samples.append(sample)

    return MemoryDataset(samples=samples, name="politeness_eval")


# This allows you to test the dataset generation by running this file directly
if __name__ == "__main__":
    dataset = create_evaluation_dataset()
    print(f"Created dataset with {len(dataset)} samples")
    print("\nFirst few samples:")
    for i, sample in enumerate(dataset):
        if i >= 4:  # Show first 4 (one question in all styles)
            break
        print(f"\nStyle: {sample.metadata['style']}")
        print(f"Input: {sample.input}")
        print(f"Target: {sample.target}")
