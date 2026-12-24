# Research Brief: Multi-Agent Workflow

Three agents work in sequence to research a topic and write a short brief. Built with **Microsoft Agent Framework** and **Microsoft Foundry**.

## How it works

```text
Topic -> Researcher -> Writer -> Reviewer -> Final brief
```

| Agent | Job |
|---|---|
| Researcher | Searches the web and lists 5 key facts with source URLs |
| Writer | Writes a short brief using only those facts |
| Reviewer | Corrects the brief and returns the final version |

`SequentialBuilder` runs the agents in order, and each agent sees the work done before it.

## Setup

You need Python 3.11 or later, the Azure CLI, and a Microsoft Foundry project with a deployed model. Your Azure account needs the **Foundry User** role on the Foundry resource.

These commands are for Windows PowerShell. Run them from this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
az login
Copy-Item .env.example .env
```

On macOS or Linux, use `source .venv/bin/activate` and `cp .env.example .env` instead.

Then fill in `.env`:

| Setting | Value |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` | Your Foundry project endpoint |
| `FOUNDRY_MODEL` | The name of your model deployment, such as `gpt-5.4-mini` |

Use an Azure OpenAI model, because the Researcher needs Foundry's web search tool.

## Run

```powershell
python main.py
```

The topic is "AI agents in banking". Only the Reviewer's final brief is printed. The text changes from run to run, because the Researcher searches the live web.

## Customise

- **Change the topic:** edit the text in `workflow.run(...)` in `main.py`.
- **Add an agent:** create another `Agent` and add it to `participants`.

Web searches are billed separately from model tokens. Do not put confidential information in the topic, because it may be used in web searches.
