# LangChain Pet Name Generator 🐶

A simple AI application that generates cool pet names using **LangChain**, **OpenRouter LLMs**, and **Streamlit**.

## Features

- Generate creative pet names
- Specify animal type and color
- Choose number of suggestions
- LangChain PromptTemplate + LCEL pipeline
- Agent with tools (Wikipedia + Math)

## Tech Stack

- Python
- LangChain
- OpenRouter API
- Streamlit
- Wikipedia Tool
- dotenv

## Project Architecture

Streamlit UI → LangChain Prompt → LLM (OpenRouter) → Output Parser → Response

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/langchain-pet-name-generator.git

cd langchain-pet-name-generator

pip install -r requirements.txt