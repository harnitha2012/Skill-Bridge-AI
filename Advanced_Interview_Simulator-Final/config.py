# import os
# from dotenv import load_dotenv

# load_dotenv()

# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# if not GEMINI_API_KEY:
#     raise ValueError(
#         "GEMINI_API_KEY is missing. Please add it to the .env file."
#     ) 


import os

from dotenv import load_dotenv


# Load variables from .env
load_dotenv()


# Gemini API key
GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)


# Development/demo mode
#
# True  = do not call Gemini
# False = use real Gemini API
#
DEMO_MODE = (
    os.getenv(
        "DEMO_MODE",
        "False"
    ).lower()
    == "true"
)


if not GEMINI_API_KEY and not DEMO_MODE:

    raise ValueError(
        "GEMINI_API_KEY is missing. "
        "Add it to your .env file."
    )
