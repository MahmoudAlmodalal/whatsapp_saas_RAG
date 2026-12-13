# Rasan | رسن

An Arabic-first support chatbot workspace. Companies can organize reference documents for a question-answering assistant and manage knowledge bases and conversation settings from a right-to-left dashboard. This repository is an application workspace, not a hosted messaging service.

| Directory | Purpose |
| --- | --- |
| `artifacts/whatsapp-dashboard/` | React and Vite dashboard |
| `artifacts/api-server/` | Express gateway for the dashboard |
| `artifacts/backend/` | FastAPI backend, document processing, and retrieval |
| `lib/` | Shared API contracts, client hooks, and data packages |

## Local development

See [the workspace notes](replit.md) for the frontend and gateway commands and [the backend guide](artifacts/backend/README.md) for server configuration. The full stack requires local services and environment settings. Do not commit provider keys or test with customer files without authorization.

The document splitter can be tested separately, without starting a server or contacting a model or messaging provider:

```sh
python -m unittest discover -s tests -v
```

These tests use synthetic English and Arabic text. They do not verify the end-to-end retrieval pipeline or delivery integrations.
