# Project Summary — LLM Inference with OpenAI API

## Objective
Demonstrate how to call GPT models via the OpenAI API to generate text responses from natural language prompts, using the latest Responses API.

## Technical Stack

| Component | Detail |
|---|---|
| **Model** | GPT-5-nano via OpenAI API |
| **API** | OpenAI Responses API (`client.responses.create`) |
| **Auth** | API key via `.env` + `python-dotenv` |
| **Language** | Python |

## Implementation Details

### Authentication
```python
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

### API Call
```python
response = client.responses.create(
    model="gpt-5-nano",
    input="your prompt here"
)
print(response.output_text)
```

### Scripts

| File | Prompt | Purpose |
|---|---|---|
| `inference.py` | Explain what AI is in Vietnamese in 3 sentences | Demonstrates text generation |
| `openai_text.py` | How many provinces does Vietnam have? | Demonstrates factual Q&A |

## Project Structure

```
llm-inference-openai/
├── inference.py
├── openai_text.py
├── notebook.ipynb
├── project_summary.md
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## References
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
