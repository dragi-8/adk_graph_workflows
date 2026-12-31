# Article Review Workflow

This example uses Google ADK to draft an article, review it, and route it for revision when needed.

## Workflow

1. `writer_agent` drafts an article from the user's topic.
2. `reviewer_agent` returns structured article text, feedback, and an integer score from 1 to 10.
3. `route_agent` approves scores of 8 or higher, or sends lower-scoring drafts back for revision.
4. The workflow allows up to three revisions before displaying the result.

## Run

Install Google ADK and LiteLLM, set `DEEPSEEK_API_KEY` in your shell, then start the web UI from the repository root:

```bash
python -m pip install google-adk litellm
adk web graph_workflows
```

Select `article_workflow` in the UI. Never commit a real API key or local `.env` file.

This is a writing and review demonstration. Review generated content for accuracy and suitability before using it.
