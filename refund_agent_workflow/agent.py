from google.adk.agents.llm_agent import Agent
from google.adk import Event,Workflow
from google.adk.workflow import START
import os
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel
from typing import Literal

class Query(BaseModel):
    query:str
    Ticket:Literal['technical','general','billing']

classifier_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='calssifier_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a support agent for an edtech so according to the query of the user direct them to the department they match with .So on the base of the query choose technical, billing or general  ',
    output_schema=Query

)

technical_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='technical_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a technical support agent of an edtech so help the users with their problems related to technical issues and guide them through the prblem to the issue '
    
)

billing_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='billing_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a billing support agent of an edtech so help the users with their problems related to billing and related issues and guide them through the problem to the issue .And also as itis related to finances to stay careful and dont make any issues which may cause issue to the user'
    
)

general_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='general_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a general support agent of an edtech so help the users with their problems  issues and guide them through the problem to the issue .Also please dont generate courses name from yourself '
    
)

def route_agent(node_input:Query):
    return Event(output=node_input,route=node_input.Ticket)

root_agent=Workflow(
    name='support_agent',
    edges=[(START,classifier_agent,route_agent),
           (route_agent,{'technical':technical_agent,'billing':billing_agent,'general':general_agent})])
