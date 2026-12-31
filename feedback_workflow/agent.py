from google.adk.agents.llm_agent import Agent
from google.adk.workflow import START, JoinNode, Workflow
import os
from google.adk.models.lite_llm import LiteLlm


sentiment_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='sentiment_agent',
    description='A helpful assistant for user questions.',
    instruction='Your taks is to answer the sentiment of the user feedback given.You can categorize it in positive,negative ,neutral or mixed  ',
)

issue_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='issue_agent',
    description='A helpful assistant for user questions.',
    instruction='Your task is to spot the issues in the user feedback and list them so the team can closely look  into it   ',
)
suggestion_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='suggestion_agent',
    description='A helpful assistant for user questions.',
    instruction='Your task is to spot out the suggestions which the customer has talked about in his review or feedback and list them so we can take them in account and make our user experience great  ',
)


join_node=JoinNode(name='join_node')

summary_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='summary_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a course quality analyst at a edtech .Compile and make a summary of all the parts provided and make them a summary highlighting positivs ,suggestions,negative and pls narrate only users narrative dont say your part on anything and donnt add anything from yourself ',
)


feedback_workflow=Workflow(name='feedback_workflow',
                     edges=[(START,sentiment_agent,join_node),
                            (START,suggestion_agent,join_node),
                            (START,issue_agent,join_node),
                            (join_node,summary_agent)])

root_agent = feedback_workflow
