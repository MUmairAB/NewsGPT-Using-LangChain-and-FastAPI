"""
FastAPI app that summarizes a news article from its URL.

LangChain loads the web page and the BART-Large-CNN model on HuggingFace
writes the summary.
"""

import os

import requests
from bs4 import SoupStrainer
from fastapi import FastAPI, HTTPException
from huggingface_hub import InferenceClient
from huggingface_hub.errors import HfHubHTTPError
from langchain_community.document_loaders import WebBaseLoader
from pydantic import HttpUrl


SUMMARY_MODEL = "facebook/bart-large-cnn"
REQUEST_TIMEOUT_SECONDS = 60

app = FastAPI(title="NewsGPT")


def load_article_text(article_url):
    """Return the paragraph text of a news article."""
    loader = WebBaseLoader(
        article_url,
        # Keep only the paragraphs, because menus and links would fill the
        # limited input of the model before the article starts.
        bs_kwargs={"parse_only": SoupStrainer("p")},
        bs_get_text_kwargs={"separator": " ", "strip": True},
        requests_kwargs={"timeout": REQUEST_TIMEOUT_SECONDS},
        raise_for_status=True,
    )
    documents = loader.load()

    return " ".join(document.page_content for document in documents).strip()


def summarize_text(article_text):
    """Summarize the text with the hosted BART model."""
    client = InferenceClient(
        provider="hf-inference",
        api_key=os.environ["HUGGINGFACEHUB_API_TOKEN"],
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    # BART reads about 1,024 tokens, so the end of a long article is cut off.
    summary = client.summarization(
        article_text,
        model=SUMMARY_MODEL,
        truncation="longest_first",
    )

    return summary.summary_text


@app.get("/")
def show_welcome_message():
    return {"message": "Welcome to NewsGPT Website"}


@app.get("/summary")
def summarize_article(URL: HttpUrl):
    if not os.environ.get("HUGGINGFACEHUB_API_TOKEN"):
        raise HTTPException(500, "Set the HUGGINGFACEHUB_API_TOKEN environment variable")

    try:
        article_text = load_article_text(str(URL))
    except requests.RequestException as error:
        raise HTTPException(502, "The article could not be loaded") from error

    if not article_text:
        raise HTTPException(422, "No article text was found on this page")

    try:
        summary = summarize_text(article_text)
    except HfHubHTTPError as error:
        # HuggingFace returns 402 when the account of the token has no credits.
        if error.response.status_code == 402:
            raise HTTPException(502, "Your HuggingFace account has no inference credits") from error
        raise HTTPException(502, "The summary model did not return a result") from error

    return {"Summary of the news article": summary}
