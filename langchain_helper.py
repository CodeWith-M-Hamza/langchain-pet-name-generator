

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.agent_toolkits.load_tools import load_tools

from langchain_classic.agents import initialize_agent, AgentType

import os 

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')

def generate_pet_name(animal_type, num_names,animal_color):
    prompt_template_name = PromptTemplate(
        input_variables=['animal_type', 'num_names','animal_color'],
        template='I have a pet {animal_type}, and I want a cool name for it. Can you suggest {num_names} names and also tell me the color of the {animal_color} animal type?'
    )
    llm = ChatOpenAI(
        model='gpt-4o',
        temperature=0.9,
        api_key=api_key,
        base_url='https://openrouter.ai/api/v1/'
    )
    
    # Use LCEL pipe operator instead of LLMChain
    chain = prompt_template_name | llm | StrOutputParser()
    
    # Use invoke() instead of calling the chain directly
    response = chain.invoke({'animal_type': animal_type, 'num_names': num_names,'animal_color': animal_color})
    
    # return response.content  # For ChatOpenAI, use .content instead of ['text']
    return response
def langchain_agent():
    llm = ChatOpenAI(
        temperature=0.9,
        api_key=api_key,
        base_url='https://openrouter.ai/api/v1/'
    )
    tools = load_tools(['wikipedia','llm-math'], llm=llm)
    agent = initialize_agent(
        tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True
    )
    result = agent.invoke(
        "Use Wikipedia to find the average lifespan of a dog, then multiply that number by 3."
    )
    print(result)
if __name__ == '__main__':
    print(generate_pet_name(animal_type='dog', num_names=5,animal_color='black'))
    print(langchain_agent())
