# Education Support Routing Workflow

This example classifies an education-support request and routes it to a specialist agent.

## Workflow

1. `classifier_agent` returns a structured category: `technical`, `billing`, or `general`.
2. `route_agent` uses that category to select the matching support agent.
3. The selected specialist responds to the user's request.

The billing agent provides guidance only. This workflow does not access accounts, issue refunds, or perform financial transactions.

## Run

Install Google ADK and LiteLLM, set `DEEPSEEK_API_KEY` in your shell, then start the web UI from the repository root:

```bash
python -m pip install google-adk litellm
adk web graph_workflows
```

Select `refund_agent_workflow` in the UI. Do not commit credentials or personal customer data.

Classification and responses are model-generated and should be reviewed before being used to make support or billing decisions.
