from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.groq import Groq

from dotenv import load_dotenv
load_dotenv()

def celsius_to_fh(celsius_temperature: float): # criando função junto com a docstring
    """
    Converte celsius para fahrenheit.

    Args:
        celsius_temperature (float): Temperatura em graus celsius

    Returns:
        float: Temperatura convertida em graus fahreinheit
    """
    return (celsius_temperature * 9/5) + 32

agent = Agent( # criando agente
    model=Groq(id="llama-3.3-70b-versatile"), # passando o modelo
    tools=[
        TavilyTools(),
        celsius_to_fh, # adicionando a função criada para o modelo
    ],
    debug_mode=True
    
)

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em São Paulo em Fahreinheit")