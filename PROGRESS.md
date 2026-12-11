# Progress

## Plan
1. [ ] Skeleton, config, JSONL logger, first API call
   - [x] 1a. Scaffolding files (.gitignore, pyproject, .env.example, package stub)
   - [x] 1b. venv + install + git init + connect to GitHub (pushed)
   - [x] 1c. config.py + first Claude call (scripts/hello_claude.py) - works
   - [ ] 1d. logging_utils.py (JSONL trace writer) + tests
2. [ ] Agent loop + calculator tool
3. [ ] file_tool + web_search
4. [ ] sql_query (read-only user, parser, limits)
5. [ ] Eval harness (40-60 tasks, graders, metrics)
6. [ ] Experiments (2+ settings) + README with results table and diagram
7. [ ] Optional: Streamlit demo

## Decisions
- Python 3.12, Windows, Git Bash, VS Code
- Repo: github.com/HodaAbdelaaty/toolagent (public, MIT)
- Local path: C:\Users\HodaA\Desktop\USC\Projects\toolagent
- Search API: Tavily (to confirm in step 3)
- Models to compare: claude-haiku-5-5 vs claude-sonnet-5-5

## Open questions
- How does Hoda connect to MySQL `pypi_risk` today (Workbench? script?) - needed for step 4
- Anthropic API key + credit - needed end of step 1
