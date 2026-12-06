# Import Giky API workflows into MLflow Skill Registry

Use this importer to make 20 existing [Giky API](https://gikyapi.com/) visual workflow instructions available for internal review. The workflows cover planning product photography, campaign variants and short videos, inspecting model inputs, and preparing generation work for approval. They use Giky's existing public Skills repo at a pinned Git commit.

## Prerequisites

Install MLflow 3.18.0 and Git. Use a Skill Registry enabled MLflow tracking server where your account can create skills. The command imports draft versions into the chosen organization by default.

```sh
python -m pip install 'mlflow==3.18.0'
python import_giky_skills.py --tracking-uri http://127.0.0.1:5000 --organization giky-api
```

Review the returned names and versions before activating a draft. Re-running against the exact same Git commit reuses matching versions and leaves their current status unchanged. A different Git commit creates new versions under MLflow's rules.

This installation moves text instructions only. It needs no Giky API credentials and makes no Giky API requests or model calls. An agent running a later Giky workflow may need its own connection and approval for paid generation. See [Giky's MCP configuration guide](https://gikyapi.com/docs/mcp/) for that separate setup.
