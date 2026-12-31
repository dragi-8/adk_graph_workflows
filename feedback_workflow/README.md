# Feedback Analysis Workflow

This example analyzes a piece of user feedback through parallel specialist agents and combines their findings.

## Workflow

- `sentiment_agent` classifies the feedback as positive, negative, neutral, or mixed.
- `issue_agent` identifies reported problems.
- `suggestion_agent` extracts improvement suggestions.
- A join node gathers the specialist outputs and `summary_agent` produces a combined summary.

## Run

Install Google ADK and LiteLLM, set `DEEPSEEK_API_KEY` in your shell, then start the web UI from the repository root:

```bash
python -m pip install google-adk litellm
adk web graph_workflows
```

Select `feedback_workflow` in the UI. Keep API keys in environment variables or a local secrets manager; do not commit them.

The output is model-generated and may miss context or misclassify feedback. Treat it as an aid for review, not as a substitute for human judgment.
