# Mistral Chat Completion Example

A minimal Python example that sends one chat completion request to Mistral's API using the official `mistralai` SDK with the `mistral-small-latest` model.

Docs: https://docs.mistral.ai/inference/conversations/chat-completion

## 1. Generate an API key in Mistral Studio

1. Sign in at [console.mistral.ai](https://console.mistral.ai/).
2. Open the **API Keys** page (Plan & Billing → API Keys).
3. Click **Create new key**, give it a name, and copy the generated key.

The key is shown only once — store it somewhere safe.

## 2. Set the environment variable

```bash
export MISTRAL_API_KEY="your_api_key_here"
```

## 3. Install and run

From the project folder:

```bash
pip install -r requirements.txt
python main.py
```

The script sends a single request to `mistral-small-latest` and prints the assistant's reply.
