"""
Main Evaluation Task for Politeness Study

This is the entry point for running the evaluation. It defines a Task
that Inspect AI can discover and run.

To run this evaluation:
    inspect eval src/tasks.py --model anthropic/claude-sonnet-4-0
    inspect eval src/tasks.py --model openai/gpt-4o-mini

The task will:
1. Load all questions with their style variations (neutral, polite, urgent, polite_urgent)
2. Send each question to the model
3. Score the responses for accuracy, length, and helpfulness
4. Save results for analysis
"""

from inspect_ai import Task, task
from inspect_ai.solver import generate

# Import our custom modules
from dataset import create_evaluation_dataset
from scorers import accuracy_scorer, length_scorer, helpfulness_scorer


@task
def politeness_eval():
    """
    Main evaluation task for testing how politeness affects model responses.

    The @task decorator tells Inspect AI that this function defines an
    evaluation that can be run from the command line.

    Returns:
        Task: An Inspect AI Task configured with our dataset and scorers
    """
    return Task(
        # Load our dataset with all style variations
        dataset=create_evaluation_dataset(),

        # The solver chain - just generate() for simple Q&A
        # generate() sends the input to the model and collects the response
        solver=[generate()],

        # Our three scorers to evaluate each response
        scorer=[
            accuracy_scorer(),
            length_scorer(),
            helpfulness_scorer(),
        ],

        # Sandbox configuration (None = no sandboxing needed for simple Q&A)
        sandbox=None,
    )


@task
def politeness_eval_quick():
    """
    A quick version of the evaluation for testing.

    This uses only the first 4 samples (1 question in all 4 styles)
    to quickly verify the setup is working before running the full eval.

    Usage:
        inspect eval src/tasks.py@politeness_eval_quick --model anthropic/claude-sonnet-4-0
    """
    full_dataset = create_evaluation_dataset()

    # Take just the first 4 samples (one question in all styles)
    quick_samples = list(full_dataset)[:4]

    from inspect_ai.dataset import MemoryDataset
    quick_dataset = MemoryDataset(samples=quick_samples, name="politeness_eval_quick")

    return Task(
        dataset=quick_dataset,
        solver=[generate()],
        scorer=[
            accuracy_scorer(),
            length_scorer(),
            helpfulness_scorer(),
        ],
    )


# When you run: inspect eval src/tasks.py
# Inspect will discover the politeness_eval task and run it
