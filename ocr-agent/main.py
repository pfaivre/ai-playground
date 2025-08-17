from difflib import Differ
from pathlib import Path
import base64
import httpx
import logging
import os
import shutil
import sys

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from stringcomp import show_comparison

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

    # Fetch audio data
    with open(file, "rb") as f:
        file_data = f.read()
        image_data = base64.b64encode(file_data).decode("utf-8")

    # Pass to LLM
    llm = init_chat_model(model)

    message = {
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": "Read the text from this image:",
            },
            {
                "type": "image_url",
                "image_url": f"data:image/png;base64,{image_data}"
            },
        ],
    }
    response = llm.invoke([message])
    return response.text()


if __name__ == "__main__":
    init()

    # pixtral-large-latest
    # "Our first frontier-class multimodal model."
    # model = "mistralai:pixtral-large-latest"

    # pixtral-12b-latest
    # "A 12B model with image understanding capabilities in addition to text."
    model = "mistralai:pixtral-12b-latest"

    temperature = 0.5

    try:
        # Small and easy example for debugging
        # ====================================
        input_file_path = Path("samples/gavroche-mini.png")
        expected_result = Path("samples/gavroche-mini.txt").read_text()

        logger.info(f"Q: \"{input_file_path}\"")
        result = transcribe(file=input_file_path, model=model, temperature=temperature)
        logger.info(f"A: \"{result}\"")

        print("\nComparison results:")
        print("Left: expected text <=== ===> Right: extracted text")
        s = shutil.get_terminal_size()
        show_comparison(expected_result, result, width=int((s.columns-5)/2))

        # # Complete page with deteriorations
        # # =================================
        # input_file_path = Path("samples/gavroche-small-tinted-stained.png")
        # expected_result = Path("samples/gavroche.txt").read_text()

        # logger.info(f"Q: \"{input_file_path}\"")
        # result = transcribe(file=input_file_path, model=model, temperature=temperature)
        # # logger.info(f"A: \"{result}\"")

        # print("\nComparison results:")
        # print("Left: expected text <=== ===> Right: extracted text")
        # s = shutil.get_terminal_size()
        # show_comparison(expected_result, result, width=int((s.columns-5)/2))

    except KeyboardInterrupt:
        logger.debug("Keyboard interrupt, exiting.")
        exit(0)
    except Exception as ex:
        logger.error(ex)
        exit(1)

