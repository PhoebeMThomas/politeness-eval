# Politeness & Urgency Prompt Evaluation

Does saying "please" or "this is very important" change how AI models respond?

This project tests how different AI models respond to the same questions when phrased with varying levels of politeness and urgency.

## What This Project Does

We take simple questions like:
- "What is the capital of France?"

And test 4 different ways of asking:

| Style | Example |
|-------|---------|
| Neutral | "What is the capital of France?" |
| Polite | "Please tell me, what is the capital of France?" |
| Urgent | "This is very important - what is the capital of France?" |
| Polite + Urgent | "Please, this is very important - what is the capital of France?" |

Then we measure:
- **Accuracy**: Did the model answer correctly?
- **Length**: How many words in the response?
- **Helpfulness**: How friendly/helpful does the response sound?

## Models You Can Test (Free!)

| Provider | Models | Free Tier |
|----------|--------|-----------|
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash | ~1,000 requests/day |
| **Groq** | Llama 4, Llama 3.3 70B, Mistral | ~14,400 requests/day |

Both are completely free - no credit card required!

## Quick Start (Step by Step)

### Step 1: Install Python

Make sure you have Python 3.10 or newer. Check by running:
```bash
python3 --version
```

### Step 2: Clone This Repository

```bash
git clone https://github.com/YOUR_USERNAME/politeness-eval.git
cd politeness-eval
```

### Step 3: Create a Virtual Environment

A virtual environment keeps this project's packages separate from your other Python projects.

```bash
# Create the virtual environment
python3 -m venv venv

# Activate it (you'll need to do this each time you work on the project)
source venv/bin/activate  # On Mac/Linux
# OR
venv\Scripts\activate     # On Windows
```

Your terminal prompt should now show `(venv)` at the beginning.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Get Your Free API Keys

You need API keys to access the AI models. These are like passwords that let your code talk to the AI services.

#### Option A: Google Gemini (Recommended)
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click **"Get API key"** in the left sidebar
4. Click **"Create API key"**
5. Copy the key (starts with `AIza...`)

#### Option B: Groq (Runs Llama models)
1. Go to [Groq Console](https://console.groq.com/)
2. Sign up with email or Google
3. Click **"API Keys"** in the left sidebar
4. Click **"Create API Key"**
5. Copy the key

### Step 6: Set Your API Keys

Set them as environment variables in your terminal:

```bash
# For Google Gemini:
export GOOGLE_API_KEY="your-gemini-key-here"

# For Groq:
export GROQ_API_KEY="your-groq-key-here"
```

Or create a `.env` file (copy from the template):
```bash
cp .env.example .env
# Then edit .env and paste your keys
```

### Step 7: Run a Quick Test

Let's test with just a few questions first to make sure everything works:

```bash
cd src

# Test with Google Gemini:
inspect eval tasks.py@politeness_eval_quick --model google/gemini-2.5-flash

# Or test with Groq/Llama:
inspect eval tasks.py@politeness_eval_quick --model groq/llama-3.3-70b-versatile
```

If this works, you'll see output showing the evaluation progress!

### Step 8: Run the Full Evaluation

```bash
# Test with Google Gemini
inspect eval tasks.py@politeness_eval --model google/gemini-2.5-flash

# Test with Groq/Llama
inspect eval tasks.py@politeness_eval --model groq/llama-3.3-70b-versatile

# You can test multiple models to compare them!
```

### Step 9: View Results

Inspect AI has a built-in viewer to explore your results:

```bash
inspect view
```

This opens a web interface in your browser where you can:
- See all results side by side
- Filter by question style (neutral, polite, urgent, etc.)
- Compare models
- View individual responses

## Project Structure

```
politeness-eval/
├── README.md           # This file - explains the project
├── requirements.txt    # Python packages needed
├── .env.example        # Template for your API keys
├── .gitignore          # Tells git which files to ignore
├── src/
│   ├── __init__.py     # Makes src a Python package
│   ├── tasks.py        # Main evaluation definition
│   ├── dataset.py      # Creates questions with style variations
│   └── scorers.py      # Measures accuracy, length, helpfulness
├── data/
│   └── questions.json  # The base questions to test
└── results/            # Where evaluation results are saved
```

## Customizing the Questions

To add your own questions, edit `data/questions.json`:

```json
{
  "questions": [
    {
      "id": "my_question",
      "category": "factual",
      "question": "Your question here?",
      "expected_answer": "The expected answer"
    }
  ]
}
```

## Understanding the Results

After running an evaluation, you'll see scores for each response:

- **Accuracy**: `C` (Correct) or `I` (Incorrect)
- **Length**: Number of words in the response
- **Helpfulness**: 1-5 rating (5 = most helpful)

Use `inspect view` to see detailed breakdowns by style and model.

## Troubleshooting

**"Command not found: inspect"**
Make sure you've activated your virtual environment: `source venv/bin/activate`

**"API key not found"**
Make sure you've set your environment variables. Try `echo $GOOGLE_API_KEY` to check.

**"Module not found"**
Run the evaluation from inside the `src` folder, or install the project: `pip install -e .`

**"Rate limit exceeded" (429 error)**
You've hit the free tier limit. Wait a few minutes and try again, or switch to a different model.

## Want to Add Paid Models Later?

If you want to test Claude or GPT models in the future:

1. Uncomment the providers in `requirements.txt`
2. Get API keys from [Anthropic Console](https://console.anthropic.com/) or [OpenAI Platform](https://platform.openai.com/)
3. Run with `--model anthropic/claude-sonnet-4-0` or `--model openai/gpt-4o-mini`

## Learn More

- [Inspect AI Documentation](https://inspect.aisi.org.uk/)
- [Google AI Studio](https://aistudio.google.com/) - Get free Gemini API keys
- [Groq Console](https://console.groq.com/) - Get free Groq API keys

## License

MIT License - feel free to use this for your own experiments!
