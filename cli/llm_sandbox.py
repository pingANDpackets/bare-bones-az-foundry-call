#!/usr/bin/env python3
"""
Barebones LLM call script for the 'chunin' repo.
Uses AzureOpenAI client (from openai package) with API key authentication.
"""

import os
import json
import click
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

# Config from env
ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT", "").strip()
DEPLOYMENT = os.getenv("DEPLOYMENT_NAME", "gpt-5")
API_VERSION = os.getenv("FOUNDRY_API_VERSION", "2024-12-01-preview")
API_KEY = os.getenv("OPENAI_API_KEY")

if not ENDPOINT or not API_KEY:
    raise ValueError("Please set FOUNDRY_PROJECT_ENDPOINT and OPENAI_API_KEY in your .env file.")

# Create client (API key auth)
client = AzureOpenAI(
    api_key=API_KEY,
    api_version=API_VERSION,
    azure_endpoint=ENDPOINT,
)

@click.group()
def cli():
    pass

@cli.command("run")
@click.option("--prompt-file", "-p", default="cli/prompts.json", help="Path to prompts.json")
@click.option("--idx", "-i", default=0, help="Prompt index (0-based)")
def run_prompt(prompt_file, idx):
    """Run a single prompt from the prompt pack."""
    with open(prompt_file, "r", encoding="utf-8") as f:
        prompts = json.load(f)
    prompt = prompts[idx]["prompt"]

    print(">>> Prompt:")
    print(prompt)

    response = client.chat.completions.create(
        model=DEPLOYMENT,  # deployment name = model in Foundry
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        max_completion_tokens=512
    )

    print("\n=== Response ===\n")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    cli()