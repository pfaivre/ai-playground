# research-agent

This agent will make a research only using specific sources (Wikipedia, etc.) and save the result to a file.

## usage

First, copy the `.env.template` file to `.env` then provide the values for each variables in it.

Then create the virtual environment:
```shell
source ./local-setup.sh
```

Finally, run the progam:
```shell
python ./main.py
2025-08-17 17:19:31,596 - INFO - Q: "What is the capital city of France? Write the result to a file."


> Entering new AgentExecutor chain...
2025-08-17 17:19:32,048 - INFO - HTTP Request: POST https://api.mistral.ai/v1/chat/completions "HTTP/1.1 200 OK"

Invoking: `wikipedia` with `{'query': 'capital of France'}`


Page: List of capitals of France
Summary: This is a chronological list of capitals of France. The ca
Invoking: `write_file_tool` with `{'data': 'The capital city of France is Paris.'}`


Data successfully saved to research_output.txt2025-08-17 17:19:33,295 - INFO - HTTP Request: POST https://api.mistral.ai/v1/chat/completions "HTTP/1.1 200 OK"
{"topic": "Capital of France", "summary": "The capital city of France is Paris.", "sources": ["Wikipedia"], "tools_used": ["wikipedia", "write_file_tool"]}

> Finished chain.
2025-08-17 17:19:33,578 - INFO - A: "The capital city of France is Paris."
```
An we can see it has saved the result to a file:
```shell
cat research_output.txt
--- Research Output ---
Timestamp: 2025-08-17 17:19:33

The capital city of France is Paris.
```