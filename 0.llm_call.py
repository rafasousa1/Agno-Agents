from agno.models.groq import Groq
from agno.agent import Agent

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
)

agent.print_response("Olá, Meu nome é Rafael")