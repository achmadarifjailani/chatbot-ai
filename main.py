import os

# =================================================================
# [PENTING] KUNCI RAHASIA
# =================================================================
# Pastikan kunci Google ...MTM4 (sesuai screenshot kamu)
os.environ["GOOGLE_API_KEY"] = "AIzaSyCS5TVBn1pdov8ygifGZnktu05PN5SMTM4"
os.environ["TAVILY_API_KEY"] = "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"
# =================================================================

from langchain_google_genai import ChatGoogleGenerativeAI
# PERBAIKAN DI SINI: Kita pakai pydantic standar
from pydantic import BaseModel, Field 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool 

class ResearchResponse(BaseModel):
    topic: str = Field(description="The topic of research")
    summary: str = Field(description="A detailed summary of the findings")
    sources: list[str] = Field(description="List of urls or sources used")
    tools_used: list[str] = Field(description="List of tools used")

# Kita pakai model yang paling aman & gratis: GEMINI PRO
# (Flash kadang butuh update versi beta, Pro lebih stabil)
# Kita pakai model V2.0 Flash yang ada di daftar kamu
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0
)

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant.
            You MUST answer strictly in valid JSON format matching the schema below.
            Do NOT add any introductory text like "Here is the JSON". Just the JSON.
            
            Schema:
            {format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]

agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

print("\n" + "="*50)
print("🤖 BOT GEMINI SIAP (FINAL)")
print("="*50)

query = input("Mau riset tentang apa? ")

try:
    raw_response = agent_executor.invoke({"query": query})
    
    output_text = raw_response["output"]
    output_text = output_text.strip()
    output_text = output_text.replace("```json", "").replace("```", "")
    
    structured_response = parser.parse(output_text)
    
    print("\n" + "="*20 + " HASIL PENCARIAN " + "="*20)
    print(f"Topik: {structured_response.topic}")
    print(f"Ringkasan: {structured_response.summary}")
    print(f"Sumber: {structured_response.sources}")
    print("="*50)
    
except Exception as e:
    print("\n❌ TERJADI ERROR:")
    print(e)
    if 'raw_response' in locals():
        print("\nRaw Output dari AI:", raw_response["output"])