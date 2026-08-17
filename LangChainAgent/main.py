# Converted from agent_demo.ipynb

# In[1]:
import os

import certifi
import requests
from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI


# In[2]:
os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")


# In[3]:
search_tool = TavilySearchResults(max_results=2, api_key=TAVILY_API_KEY)


# In[4]:
@tool
def get_weather_data(city: str) -> str:
    """Fetch current weather information for a city."""
    url = (
        "https://api.weatherstack.com/current?"
        f"access_key={WEATHERSTACK_API_KEY}&query={city}"
    )

    response = requests.get(url)
    data = response.json()

    if "current" not in data:
        return f"Could not fetch weather data for {city}"

    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )


# In[5]:
search_tool.invoke("What is the capital of France?")


# In[6]:
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.0,
    openai_api_key=OPENAI_API_KEY,
)


# In[7]:
response = llm.invoke("Tell me a joke about programming.")
response


# In[8]:
# client = Client()
# prompt = client.pull_prompt("hwchase17/react")
prompt = """
Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}
"""


# In[9]:
from langchain_core.prompts import PromptTemplate

react_prompt = PromptTemplate.from_template(prompt)

# Optional validation
print(react_prompt.input_variables)
# ['agent_scratchpad', 'input', 'tool_names', 'tools']


# In[10]:
tools = [search_tool, get_weather_data]

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=react_prompt,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
)

result = agent_executor.invoke(
    {
        "input": (
            "Who is the current president of the United States?"
            "and then get the weather in Washington, D.C"
        )
    }
)

print(result["output"])
