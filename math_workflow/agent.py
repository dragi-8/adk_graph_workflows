from google.adk.agents.llm_agent import Agent
from google.adk import Event,Workflow
from google.adk.workflow import START


def add_ten(node_input:str):
    return int(node_input ) +10

def double(node_input:int):
    return node_input *2

def square(node_input:int):
    return(node_input)**2

root_agent=Workflow(
    name='math_agent'
    ,edges=[(START,add_ten,double,square)]
)


