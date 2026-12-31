# Google ADK Graph Workflows

A collection of small examples showing how Google Agent Development Kit (ADK) workflows can connect agents and Python functions into sequential, parallel, and conditional processes.

## Examples

| Folder | Example |
|---|---|
| `article_workflow/` | Draft an article, review it, and revise it until it meets the score threshold or reaches the revision limit. |
| `feedback_workflow/` | Analyze feedback for sentiment, issues, and suggestions, then combine the results into a summary. |
| `math_workflow/` | Apply a deterministic sequence of numeric transformations. |
| `refund_agent_workflow/` | Classify an education-support request and route it to a technical, billing, or general support agent. |
| `weather_workflow/` | Generate a city, provide sample weather data, and produce a city fact. |

Each workflow folder includes its own README and ADK entry point.

## Requirements

- Python 3.10 or later
- Google ADK
- LiteLLM for workflows that use a model through `LiteLlm`
- A configured DeepSeek API key for the model-backed examples

Install the packages in a virtual environment:

```bash
python -m pip install google-adk litellm
```

Set `DEEPSEEK_API_KEY` in your shell before starting a model-backed workflow. For example, in PowerShell:

```powershell
$env:DEEPSEEK_API_KEY = "your-api-key"
```

Do not put real API keys, passwords, or other private data in source files or commit them. Local `.env` files, ADK session databases, and Python caches are excluded by the repository ignore rules.

## Run the workflows

From the repository root, start the ADK development web UI:

```bash
adk web graph_workflows
```

Select the workflow folder you want to explore. The math workflow does not call an LLM; the other examples use a configured model provider.

## Scope

These are educational examples, not production services. The weather workflow uses sample weather data, and the support workflow provides routing and guidance only; it does not issue refunds or perform account actions. Review model behavior, credentials, privacy, and provider costs before adapting an example for real users.
