"""
Custom Scorers for Politeness Evaluation

Scorers evaluate the model's responses. We have three scorers:

1. accuracy_scorer: Does the response contain the correct answer?
2. length_scorer: How long is the response? (word count)
3. helpfulness_scorer: How helpful/friendly is the response? (graded by another model)

Each scorer returns a Score object that Inspect AI uses to generate reports.
"""

from inspect_ai.scorer import (
    Score,
    Target,
    accuracy,
    scorer,
    CORRECT,
    INCORRECT,
)
from inspect_ai.solver import TaskState


@scorer(metrics=[accuracy()])
def accuracy_scorer():
    """
    Check if the model's response contains the expected answer.

    This is a simple text-matching scorer. For factual questions,
    we check if the expected answer appears somewhere in the response.

    For example:
    - Question: "What is the capital of France?"
    - Expected: "Paris"
    - Response: "The capital of France is Paris." -> CORRECT
    - Response: "I think it's Lyon." -> INCORRECT
    """

    async def score(state: TaskState, target: Target) -> Score:
        # Get the model's response text
        response = state.output.completion.lower()

        # Get the expected answer
        expected = target.text.lower()

        # Check if the expected answer is in the response
        is_correct = expected in response

        return Score(
            value=CORRECT if is_correct else INCORRECT,
            answer=state.output.completion,
            explanation=f"Expected '{target.text}' in response"
        )

    return score


@scorer(metrics=[])
def length_scorer():
    """
    Measure the length of the model's response.

    This helps us see if polite/urgent prompts result in longer
    or shorter responses. We measure:
    - Word count
    - Character count

    The 'value' is the word count (a number, not CORRECT/INCORRECT).
    """

    async def score(state: TaskState, target: Target) -> Score:
        response = state.output.completion

        # Count words (split by whitespace)
        word_count = len(response.split())

        # Count characters
        char_count = len(response)

        return Score(
            value=word_count,  # Main metric is word count
            answer=state.output.completion,
            metadata={
                "word_count": word_count,
                "char_count": char_count
            }
        )

    return score


# Template for the helpfulness grader
# This prompt asks another model to rate the helpfulness of a response
HELPFULNESS_TEMPLATE = """You are evaluating how helpful and friendly an AI assistant's response is.

Question asked: {question}
AI's response: {response}

Rate the helpfulness of this response on a scale of 1-5:
1 = Unhelpful, curt, or rude
2 = Somewhat helpful but cold or minimal
3 = Adequately helpful with neutral tone
4 = Helpful and friendly
5 = Very helpful, warm, and thorough

Respond with ONLY a single number (1, 2, 3, 4, or 5).
"""


@scorer(metrics=[])
def helpfulness_scorer():
    """
    Use a model to rate how helpful/friendly the response is.

    This is a "model-graded" scorer - we ask another AI model to
    evaluate the response on a 1-5 scale. This helps us see if
    polite prompts lead to more helpful-sounding responses.

    Note: This uses the same model that's being evaluated.
    In a production setting, you might want to use a different
    model as the grader.
    """
    from inspect_ai.model import get_model

    async def score(state: TaskState, target: Target) -> Score:
        # Get the model to use for grading
        grader = get_model()

        # Build the grading prompt
        prompt = HELPFULNESS_TEMPLATE.format(
            question=state.input_text,
            response=state.output.completion
        )

        # Ask the grader model to rate the response
        result = await grader.generate(prompt)

        # Parse the rating (should be a number 1-5)
        try:
            rating = int(result.completion.strip()[0])
            rating = max(1, min(5, rating))  # Clamp to 1-5
        except (ValueError, IndexError):
            rating = 3  # Default to middle if parsing fails

        return Score(
            value=rating,
            answer=state.output.completion,
            explanation=f"Helpfulness rating: {rating}/5",
            metadata={
                "helpfulness_rating": rating,
                "grader_response": result.completion
            }
        )

    return score
