from google.adk.agents.llm_agent import Agent
from google.adk import Event,Workflow
from google.adk.workflow import START
import os
from google.adk.models.lite_llm import LiteLlm



city_generator_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='city_generator_agent',
    description='A helpful assistant for user questions.',
    instruction='Generate a random name of a city.And only return the name ',
)
compiler_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='compiler_agent',
    description='A helpful assistant for user questions.',
    instruction='Generate a fact about the city given make sure it should be unique')

def get_weather(node_input:str):
    return Event(output=node_input,state={'city':node_input,'weather':'12 celsius'} )

def show_message(node_input:str,city:str='',weather:str=''):
    result=(f'City: {city}\n'
            f'Current weather:  {weather} \n'
            f'interesting_fact:  {node_input}')
     
    return Event(message=result)

root_agent=Workflow(
    name='city_workflow',
    edges=[(START,city_generator_agent,get_weather,compiler_agent,show_message)]
)    

