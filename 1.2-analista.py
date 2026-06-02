from agno.agent import Agent
from agno.tools.yfinance import YFinanceTools
from agno.models.groq import Groq

from dotenv import load_dotenv
load_dotenv()

agent = Agent( # criando agente
    model=Groq(id="llama-3.3-70b-versatile"), # passando o modelo
    tools=[YFinanceTools()], # passando uma lista das ferramentas que o modelo vai ter a disposição
    instructions="Devolva o resultado final em forma de tabela, sem textos adicionais"
)

agent.print_response("Qual a cotação da Amazon atualmente?", stream=True)