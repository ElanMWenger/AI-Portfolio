from .base import BaseConfig

class DevelopmentConfig(BaseConfig):

    DEFAULT_MODEL = "gpt-3.5-turbo"
    FALLBACK_MODEL = "gpt-3.5-turbo"

    #Limits
    MAX_TOKENS = 500
    MAX_CONTEXT_LENGTH = 2000

    #Aggressive caching 
    ENABLE_CACHING = True
    CACHE_TTL = 3600

    #Logging
    LOG_LEVEL = "DEBUG"
    LOG_RESPONSE_CONTENT = True

    #Safety Limits
    MAX_REQUESTS_PER_MINUTE = 20
    MAX_COST_PER_REQUEST = .10

    

