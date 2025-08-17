import logging
import os
import sys
import base64
import httpx
from pathlib import Path

from dotenv import load_dotenv
from mistralai import Mistral


logger = logging.getLogger()
logger.setLevel(logging.DEBUG)


class CustomFormatter(logging.Formatter):

    grey = "\033[00;30m"
    yellow = "\033[01;33m"
    red = "\033[00;31m"
    bold_red = "\033[01;31m"
    blue = "\033[00;36m"
    reset = "\x1b[0m"
    # format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s (%(filename)s:%(lineno)d)"
    format = "%(asctime)s - %(levelname)s - %(message)s"

    FORMATS = {
        logging.DEBUG: grey + format + reset,
        logging.INFO: format + reset,
        logging.WARNING: yellow + format + reset,
        logging.ERROR: red + format + reset,
        logging.CRITICAL: bold_red + format + reset
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)


def init():
    # Logging
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)
    formatter = CustomFormatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    # Environment
    load_dotenv()


def transcribe(file: Path, model: str, temperature: float) -> str:

    api_key = os.environ["MISTRAL_API_KEY"]

    # Initialize the Mistral client
    client = Mistral(api_key=api_key)

    # Get the transcription
    with open(file, "rb") as f:
        transcription_response = client.audio.transcriptions.complete(
            model=model,
            file={
                "content": f,
                "file_name": f.name,
            },
            ## language="en"
        )

    # Print the content of the response
    return transcription_response.text


if __name__ == "__main__":
    init()

    # voxtral-small-latest
    # "Our first model with audio input capabilities for instruct use cases."
    # model = "voxtral-small-latest"

    # voxtral-mini-latest
    # "A mini version of our first audio input model."
    model = "voxtral-mini-latest"

    temperature = 0.5

    try:
        file = Path("samples/French_Can_you_tell_me_more_about_this_place.mp3")

        logger.info(f"Q: \"{file}\"")
        result = transcribe(file=file, model=model, temperature=temperature)
        logger.info(f"A: \"{result}\"")
    except KeyboardInterrupt:
        logger.debug("Keyboard interrupt, exiting.")
        exit(0)
    except Exception as ex:
        logger.error(ex)
        exit(1)

