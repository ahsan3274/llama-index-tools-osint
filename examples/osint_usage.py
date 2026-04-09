"""
OSINT Tool for LlamaIndex — Usage Examples

Run these examples to see the OSINT tool in action.
Prerequisites: pip install llama-index-tools-osint llama-index-llms-openai llama-index-agent-openai
"""

# ──────────────────────────────────────────────────────────────
# Example 1: Basic Agent Usage
# ──────────────────────────────────────────────────────────────
from llama_index.tools.osint import OSINTToolSpec
from llama_index.agent.openai import OpenAIAgent
from llama_index.llms.openai import OpenAI

# Initialize with your API key (get one at https://osint.ahsan-tariq-ai.xyz)
osint = OSINTToolSpec(api_key="osint_your_key_here")

# Create an agent with OSINT tools
agent = OpenAIAgent.from_tools(
    tools=osint.to_tool_list(),
    llm=OpenAI(model="gpt-4o"),
    verbose=True,
)

# Ask about current events
response = agent.chat("What's happening in cybersecurity today?")
print(response)

# Ask for domain intelligence
response = agent.chat("Do a recon on example.com")
print(response)


# ──────────────────────────────────────────────────────────────
# Example 2: Direct Tool Usage
# ──────────────────────────────────────────────────────────────
osint = OSINTToolSpec(api_key="osint_your_key_here")

# Get all 15 category reports
reports = osint.get_enriched_reports()
print(reports)

# Get a single category
cyber = osint.get_enriched_reports(category="cybersecurity")
print(cyber)

# List categories
categories = osint.get_categories()
print(categories)

# Domain recon
recon = osint.domain_recon("github.com")
print(recon)

# Social lookup
profiles = osint.social_lookup("zuck")
print(profiles)


# ──────────────────────────────────────────────────────────────
# Example 3: Query Engine Integration
# ──────────────────────────────────────────────────────────────
from llama_index.core.tools.query_engine import ToolQueryEngine
from llama_index.core import VectorStoreIndex, Document

# You can combine OSINT tools with your own documents
documents = [Document(text="My internal security policy document...")]
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()

# Wrap as a tool and combine with OSINT
from llama_index.core.tools import QueryEngineTool

doc_tool = QueryEngineTool.from_defaults(
    query_engine=query_engine,
    description="Internal security policy documents",
)

from llama_index.agent.openai import OpenAIAgent

agent = OpenAIAgent.from_tools(
    tools=[doc_tool] + osint.to_tool_list(),
    llm=OpenAI(model="gpt-4o"),
)

# Agent can now use both your docs and live OSINT
response = agent.chat(
    "Compare our internal security policy with today's cybersecurity threats"
)
print(response)
