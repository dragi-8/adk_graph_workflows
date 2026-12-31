# Math Workflow

A deterministic Google ADK workflow that passes a numeric input through three Python functions:

1. Convert the input to an integer and add 10.
2. Double the result.
3. Square the result.

For example, an input of `2` follows `2 -> 12 -> 24 -> 576`.

## Run

Install Google ADK and launch the development web UI from the repository root:

```bash
python -m pip install google-adk
adk web graph_workflows
```

Select `math_workflow` in the UI. This example does not call an LLM or require a model API key.
