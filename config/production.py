from .base import BaseConfig

class ProductionConfig(BaseConfig):

    DEFAULT_MODEL = "gpt-4-turbo-preview"
    FALLBACK_MODEL = "gpt-3.5-turbo"

    #Limits
    MAX_TOKENS = 2000
    MAX_CONTEXT_LENGTH = 8000

    #Aggressive caching 
    ENABLE_CACHING = True
    CACHE_TTL = 300

    #Logging
    LOG_LEVEL = "INFO"
    LOG_RESPONSE_CONTENT = False

    #Safety Limits
    MAX_REQUESTS_PER_MINUTE = 100
    MAX_COST_PER_REQUEST = 1.00

    

