import logging
import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.chat_models import init_chat_model
from pydantic import BaseModel

from tools import wikipedia_tool, write_file_tool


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


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


def make_research(query: str, model: str, temperature: float) -> str:

    # Connector to the LLM provider
    llm = init_chat_model(model=model, temperature=temperature)

    # Define how to parse the response
    parser = PydanticOutputParser(pydantic_object=ResearchResponse)

    # Define the prompt characteristics
    prompt = ChatPromptTemplate.from_messages(messages=[
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]).partial(format_instructions=parser.get_format_instructions())

    # The most interesting part: we give the agent some capabilities.
    # This defines how we want the LLM to solve the input query.
    # If left empty, it will automatically choose a set of default tools depending on the nature of the request.
    # the order of the tools do not matter.
    tools = [
        wikipedia_tool,
        write_file_tool,
    ]

    # Finally, we can instantiate an agent that will answser the request using the given tools.
    agent = create_tool_calling_agent(
        llm=llm,
        prompt=prompt,
        tools=tools,
    )
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    try:
        raw_response = agent_executor.invoke(input={
            "query": query,
        })
    except Exception as ex:
        logger.error(f"Error while invoking the LLM: {ex}")
        raise

    try:
        structure_reponse = parser.parse(raw_response.get("output"))
    except Exception as ex:
        logger.error(f"Error while parsing the response: {ex}")
        raise

    return structure_reponse.summary


if __name__ == "__main__":
    init()

    # mistral-small-latest
    # This one offers good balance between relevance and price
    model = "mistralai:mistral-small-latest"

    # ministral-3b-latest
    # One of the cheapest text based model from Mistral AI
    # This one might struggle to invoke some tools (for instance it might not write to a file)
    # model = "mistralai:ministral-3b-latest"

    temperature = 0.5

    try:
        # This is an example of easy to answer query.
        # Whatever model and temperature chosen, it is almost certain to answer correctly.
        query = "What is the capital city of France? Write the result to a file."

        # This query is more difficult to answer.
        # With mistral-small-latest I got 55, but with ministral-3b-latest I got 54.
        # According to several sources on the Internet, the correct answer is 54.
        # query = "How many capital cities are there in Africa? Write the result to a file."

        logger.info(f"Q: \"{query}\"")
        result = make_research(query=query, model=model, temperature=temperature)
        logger.info(f"A: \"{result}\"")
    except KeyboardInterrupt:
        logger.debug("Keyboard interrupt, exiting.")
        exit(0)
    except Exception as ex:
        exit(1)

