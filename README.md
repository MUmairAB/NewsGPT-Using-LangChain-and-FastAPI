# NewsGPT Using LangChain and FastAPI

![GitHub stars](https://img.shields.io/github/stars/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI?style=flat-square)
![GitHub forks](https://img.shields.io/github/forks/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI?style=flat-square)
![GitHub issues](https://img.shields.io/github/issues/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI?style=flat-square)
![GitHub pull requests](https://img.shields.io/github/issues-pr/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI?style=flat-square)

This repository contains NewsGPT, a prototype API that summarizes news articles, built with **LangChain** and **FastAPI**. Send the URL of a news article and the API returns a short summary.

## Table of Contents

- [1. Introduction](#introduction)
- [2. Installation](#installation)
- [3. Usage](#usage)
- [4. API Endpoints](#api-endpoints)
- [5. Screenshots of the Working App](#screenshots)
- [6. License](#license)
- [7. Contributions](#contributions)

## 1. Introduction <a name="introduction"></a>

NewsGPT uses LangChain to load the text of a news article and [BART Large CNN](https://huggingface.co/facebook/bart-large-cnn) to summarize it. BART runs on the HuggingFace Inference API, so no local GPU is necessary. FastAPI provides the web API.

BART reads only about 1,024 tokens. If an article is longer, the end of the article is not included in the summary.

The repository contains two versions:

- **newsgpt_app.py**: the app to run on your computer.
- **NewsGPT Code.ipynb**: the original Google Colab notebook from 2023. It needs a LangChain version from that time and also shows how to use OpenAI's ChatGPT as the LLM.

## 2. Installation <a name="installation"></a>

Before you begin, ensure you have Python 3.9+ installed on your system. You can then set up the project as follows:

#### 2.1 Clone the repository:

   ```bash
   git clone https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI.git
   cd NewsGPT-Using-LangChain-and-FastAPI
   ```

#### 2.2 Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

#### 2.3 Set your HuggingFace access token as an environment variable:

   ```bash
   export HUGGINGFACEHUB_API_TOKEN="your_token"
   ```

   In Windows PowerShell, use `$env:HUGGINGFACEHUB_API_TOKEN="your_token"`. You can create a token in your [HuggingFace settings](https://huggingface.co/settings/tokens). Your HuggingFace account also needs [inference credits](https://huggingface.co/docs/inference-providers/pricing), because free accounts do not include them.

## 3. Usage <a name="usage"></a>
**A)** Start the FastAPI web server:

   ```bash
   uvicorn newsgpt_app:app --reload
   ```

**B)** Open your web browser and navigate to http://localhost:8000/docs to access the Swagger documentation and try out the API endpoints.

**C)** Use the API endpoints to generate news article summaries programmatically.

## 4. API Endpoints <a name="api-endpoints"></a>

#### 4.1 /summary:
Returns the summary of a news article. Give the URL of the article in the `URL` parameter. For detailed information on how to use each endpoint, refer to the Swagger documentation available at **http://localhost:8000/docs**.

## 5. Screenshots of the Working App <a name="screenshots"></a>

Following are the snaps of the original Colab version of the app.

#### 5.1 Using the NewsGPT app in a web browser.

<img src="https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/blob/main/Images%20of%20the%20Working%20APP/Using%20the%20custom%20function%20of%20FastAPI.png?raw=true" >

#### 5.2 Using the NewsGPT app from the GitBash terminal using the [Bash Script](https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/blob/main/bash_code.sh)

<img src="https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/blob/main/Images%20of%20the%20Working%20APP/Accessing%20the%20NewsGPT's%20FastAPI%20from%20GitBash.png?raw=true" >

#### 5.3 Using the NewsGPT app from local IDE using [Python Script](https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/blob/main/Use%20NewsGPT%20from%20IDE.py).

<img src="https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/blob/main/Images%20of%20the%20Working%20APP/Using%20NewsGPT%20API%20from%20local%20IDE.png?raw=true" >
 

## 6. License <a name="license"></a>
This project is licensed under the MIT License. Feel free to use, modify, and distribute this code for your own purposes.

## 7. Contributions <a name="contributions"></a>

Thank you for using NewsGPT-Using-LangChain-and-FastAPI! If you have any questions or encounter any issues, please don't hesitate to [create an issue](https://github.com/MUmairAB/NewsGPT-Using-LangChain-and-FastAPI/issues).
