#!/usr/bin/env bash
cp .env.example .env
export $(cat .env | xargs)

# Authenticate with Azure
az login

python cli/llm_sandbox.py run -i 0
