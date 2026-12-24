import asyncio

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()


async def main():
    client = FoundryChatClient(credential=AzureCliCredential())

    researcher = Agent(
        client=client,
        name="Researcher",
        instructions="Search the web and list 5 key facts with source URLs.",
        tools=[client.get_web_search_tool()],
    )
    writer = Agent(
        client=client,
        name="Writer",
        instructions="Write a short brief using only the researcher's facts.",
    )
    reviewer = Agent(
        client=client,
        name="Reviewer",
        instructions="Correct the brief and return only the final version.",
    )

    # Runs the agents in this order, passing the work along
    workflow = SequentialBuilder(participants=[researcher, writer, reviewer]).build()
    result = await workflow.run("AI agents in banking")
    print(result.get_outputs()[-1].text)


asyncio.run(main())
