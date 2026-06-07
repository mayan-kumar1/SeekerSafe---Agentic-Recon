import json

import azure.functions as func
import logging
from master_agent import master_agent, extract_json_from_string
import asyncio
from agents import Runner, trace

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)


async def run_master_agent(domain: str):
    with trace("Production Master Agent Run"):
        result = await Runner.run(master_agent, domain)
        report = extract_json_from_string(result.final_output)
        return report


@app.route(route="analyze/{domain}", methods=["GET"])
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Python HTTP trigger function processed a request.")

    domain = req.route_params.get("domain")
    if not domain:
        return func.HttpResponse("Domain parameter is required.", status_code=400)

    report = asyncio.run(run_master_agent(domain))

    if report is None:
        return func.HttpResponse("Failed to generate a valid report.", status_code=500)

    return func.HttpResponse(
        json.dumps(report), mimetype="application/json", status_code=200
    )
