# chunin

Minimal LLM sandbox (barebones) to call your Azure AI Foundry deployment
using the modern `AzureOpenAI` client.

## Setup

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```
   Fill in your Foundry endpoint and deployment name.

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Authenticate with Azure:
   ```bash
   az login
   ```

4. Run a prompt:
   ```bash
   python cli/llm_sandbox.py run -i 0
   ```

## Notes
- The `.env` file is ignored by git (see `.gitignore`).
- Prompts are synthetic demo prompts; you can modify or add your own.
