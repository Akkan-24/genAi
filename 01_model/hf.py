from huggingface_hub import HfApi
from dotenv import load_dotenv
import os

load_dotenv("01_model/.env")

api = HfApi(token=os.getenv("HF_TOKEN"))

info = api.model_info(
    "google/gemma-2-2b-it",
    expand=["inferenceProviderMapping"]
)

print(info.inference_provider_mapping)