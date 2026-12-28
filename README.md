# College FAQ Chatbot

A lightweight Python and Streamlit chatbot that answers frequently asked college questions from a local JSON dataset.

## Live demo

Deployment pending; the live link will be added after testing.

## Features

- Select one of three sample questions or type your own.
- Case-insensitive matching with punctuation and whitespace normalization.
- Supported alternate phrasings and a clear fallback for unknown questions.
- No external AI, API keys, database, or sign-in required.

The answers are illustrative sample data, not verified university information. The chatbot uses rule-based matching, not a generative AI model.

## Run locally

```sh
pip install -r requirements.txt
streamlit run app1.py
```

Run the unit tests with `python -m unittest test_chatbot`.

## Deploy

In Streamlit Community Cloud, choose this repository, branch `main`, and main file `app1.py`. No secrets are needed.
