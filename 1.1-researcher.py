from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.groq import Groq

from dotenv import load_dotenv
load_dotenv()

agent = Agent( # criando agente
    model=Groq(id="llama-3.3-70b-versatile"), # passando o modelo
    tools=[TavilyTools()], # passando uma lista das ferramentas que o modelo vai ter a disposição
    debug_mode=True
)

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em São Paulo")