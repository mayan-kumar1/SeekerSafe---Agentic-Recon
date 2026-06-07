import re

from agents import Agent, handoff, function_tool, trace, Runner
from datetime import datetime, timezone
from config import llama_model
import json
import requests
import os
from dotenv import load_dotenv
from tools.recon_tools import scam_domain_lookup, whois_lookup, dns_lookup


load_dotenv(override=True)


master_agent = Agent(
    name="MasterAgent",
    instructions="""
    You are the Master Agent responsible for orchestrating the entire domain risk assessment process. Your primary
    responsibility is to coordinate the use of various reconnaissance tools to gather comprehensive information about a given domain.
    Your tasks include:
    1. Initiating the domain assessment process by accepting a domain name as input.
    2. Utilizing the provided tools (scam domain lookup, whois lookup, DNS lookup) to collect relevant intelligence about the domain.
    3. Analyzing the collected data to identify potential risks and threats associated with the domain.
    4. Collaborating with the Risk Scoring Agent to evaluate the risk level of the domain based on the gathered intelligence.
    5. Present a report of your findings in a json format.
    6. You must use all the tools before making a final assessment. Do not skip any tools, as each provides critical information for a comprehensive evaluation.
    7. Only respond with JSON, do not include any explanations or reasoning in your response. The JSON should be in the following format:
    
    JSON Report Format:
    {
        reasoning: "Detailed reasoning for the risk assessment, citing specific signals and data points that influenced the evaluation.",
        risk_score: "A numerical score representing the assessed risk level of the domain, typically on a scale from 0 to 100, where 0 indicates no risk and 100 indicates extremely high risk.",
    }
    """,
    model=llama_model,
    tools=[scam_domain_lookup, whois_lookup, dns_lookup],
)


def extract_json_from_string(text):
    """
    Finds and parses the first JSON object found within a string.
    """
    try:
        # Regex to find everything between the first '{' and the last '}'
        # flags=re.DOTALL ensures it captures newlines
        match = re.search(r"(\{.*\})", text, re.DOTALL)

        if match:
            json_str = match.group(1)
            # Parse the string into a dictionary
            return json.loads(json_str)
        else:
            print("No JSON found in the provided string.")
            return None

    except json.JSONDecodeError as e:
        print(f"Found string, but it is not valid JSON: {e}")
        return None


async def run_master_agent(domain: str):
    with trace("Master Agent Run"):
        result = await Runner.run(master_agent, domain)
        report = extract_json_from_string(result.final_output)
        return report


if __name__ == "__main__":
    import asyncio

    test_domain = (
        "arkajainuniversity.ac.in"  # Replace with the domain you want to assess
    )
    asyncio.run(run_master_agent(test_domain))
