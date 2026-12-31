from google.adk.agents.llm_agent import Agent
from google.adk import Event,Workflow
from google.adk.workflow import START
import os
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel,Field
from typing import Literal
MAX_REVISIONS = 3

class Review(BaseModel):
    article:str
    feedback:str
    score:int=Field(ge=1,le=10)
writer_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='writer_agent',
    description='A helpful assistant for user questions.',
    instruction='You are a aricle writer agent so when you given a topic write an article with keeping different aspects of it in mind as well like adepth ,language and others.  if  an article before hand is given with feedback the rearticulate and the write a new article using the feedback',
)

reviewer_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='reviewer_agent',
    description='A helpful assistant for user questions.',
    instruction=''' You are a strict article reviewer.

    Evaluate the provided article based on:
    - Clarity
    - Accuracy
    - Structure
    - Depth
    - Readability
    
    Give a score between 1 to 10  
    provide feedback for further improvement
    pls dont change the original article''' ,
    output_schema=Review
)

def route_agent(node_input:Review,review_count:int=0):
    if node_input.score >= 8 or review_count>= MAX_REVISIONS:
        return Event(route='finish',output=node_input)

    return Event(route='revise',output=node_input,state={'review_count':review_count +1})

def display_result(node_input,review_count:int=0)   :
    status="Article approved" if node_input.score >= 8 else "Max revision reached"

    return Event(message= f' article : {node_input.article}\n'
                 f'status: {status} \n '
                 f'review count:  {review_count}\n'
                 f'score : {node_input.score}\n',state={'review_count':0})


root_agent=Workflow(name='article_workflow',
                    edges=[(START,writer_agent,reviewer_agent,route_agent),
                    (route_agent,{'finish':display_result,'revise':writer_agent})])

