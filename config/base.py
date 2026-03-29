class BaseConfig: 

    #API Settings
    API_TIMOUT = 30
    MAX_RETRIES = 3
    RETRY_DELAY = 1

    #Model Settings
    TEMPERATURE = 0.7
    TOP_P = 1.0
    FREQUENCY_PENALTY = 0.0
    PRESENCE_PENALTY = 0.0

    #Security
    REQUIRE_API_KEYS = True
    LOG_API_CALLS = True



