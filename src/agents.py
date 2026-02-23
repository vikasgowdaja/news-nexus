import operator

from typing import Annotated,List,TypedDict

from langgraph.graph import  StateGraph,END

from langchain_core.messages import BaseMessage,HumanMessage,SystemMessage,AIMessage

from langchain_ollama import ChatOllama


class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage],operator.add]
    
    researcher_data :List[str]
    chart_data : List[dict]
    
def researcher_node(state : AngentState):
    print('\n ---(Angent:Researcher) is gatthering data ---')
    last_message= state('message ')