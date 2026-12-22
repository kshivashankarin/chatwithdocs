
import os

from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv
from pydantic import SecretStr

load_dotenv()

def get_model():
    raw_api_key = os.getenv('AZURE_API_KEY')
    return AzureChatOpenAI(
        azure_endpoint="https://ap-azureopenai.openai.azure.com/",
        azure_deployment="gpt-4.1-mini",
        api_key=SecretStr(raw_api_key) if raw_api_key else None
    )
