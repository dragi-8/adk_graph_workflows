# City and Weather Workflow

This example demonstrates a sequential Google ADK workflow that combines model output with a Python function.

## Workflow

1. `city_generator_agent` generates a city name.
2. `get_weather` returns sample state data for that city.
3. `compiler_agent` generates a fact about the city.
4. `show_message` formats the combined result.

The weather value is hard-coded sample data (`12 celsius`), not a live forecast.

## Run

Install Google ADK and LiteLLM, set `DEEPSEEK_API_KEY` in your shell, then start the web UI from the repository root:

```bash
python -m pip install google-adk litellm
adk web graph_workflows
```

Select `weather_workflow` in the UI. Do not commit a real API key or local `.env` file.
