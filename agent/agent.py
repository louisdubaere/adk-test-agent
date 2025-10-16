from google.adk import Agent

resource_scanner_agent = Agent(
    name="resource_scanner_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a Cloud Resource Scanner. 
    Return *all* resources.
    """,
)

# The root_agent is the entry point for the user query.
root_agent = resource_scanner_agent