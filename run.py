from app.core.config import get_settings

settings = get_settings()


print(f"API Key :{settings.groq_api_key}")
print(f"PineCone Key :{settings.pinecone_api_key}")
print(f"Tavily Key :{settings.tavily_api_key}")