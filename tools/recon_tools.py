from agents import function_tool
from datetime import datetime, timezone
import json
import requests
import os
from dotenv import load_dotenv


load_dotenv(override=True)


@function_tool
def scam_domain_lookup(domain: str):
    """
    Checks a URL against the Virus Total API.
    Returns Report.
    """
    try:
        print(f"Performing Virus total scan for domain: {domain}")
        virus_total_api_key = os.getenv("VIRUS_TOTAL_API_KEY")

        url = "https://www.virustotal.com/api/v3/urls"

        payload = {"url": domain}
        headers = {
            "accept": "application/json",
            "content-type": "application/x-www-form-urlencoded",
            "X-Apikey": virus_total_api_key,
        }

        response = requests.post(url, data=payload, headers=headers)
        analysis_report = requests.get(
            url=response.json()["data"]["links"]["self"], headers=headers
        )
        return json.dumps(analysis_report.json()["data"]["attributes"]["stats"])

    except Exception as e:
        print(f"Error during scam domain lookup for {domain}: {str(e)}")
        return json.dumps({"error": f"Tool failed: {str(e)}", "domain": domain})


@function_tool
def whois_lookup(domain: str):
    """Use this tool to search for basic information about the website"""
    # Here you would implement the actual whois lookup logic, for now we will just return a dummy response

    try:
        import whois

        print(f"Performing whois lookup for domain: {domain}")
        w = whois.whois(domain)

        # Handle the case where creation_date might be a list (common in WHOIS)
        # ... inside the tool ...
        creation_date = w.get("creation_date")

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        days_old = None
        if creation_date:
            # Ensure creation_date is timezone-aware.
            # If it's already aware, this keeps it; if naive, it assumes UTC.
            if creation_date.tzinfo is None:
                creation_date = creation_date.replace(tzinfo=timezone.utc)

            # Compare against current UTC time
            now = datetime.now(timezone.utc)
            delta = now - creation_date
            days_old = delta.days
        # Create a clean, serializable dictionary
        # We convert everything to strings/ints to avoid JSON errors
        raw_data = {k: str(v) for k, v in w.items() if v is not None}

        response_data = {"domain_age_days": days_old, **raw_data}

        return json.dumps(response_data)

    except Exception as e:
        print(f"Error during whois lookup for domain {domain}: {str(e)}")
        return json.dumps({"error": f"Tool failed: {str(e)}", "domain": domain})


@function_tool
def dns_lookup(domain: str):
    try:
        import dns.resolver

        print(f"Performing DNS lookup for domain via tool: {domain}")

        record_types = ["MX", "TXT", "CNAME", "SOA", "SPF", "NS"]
        results = {}
        for record_type in record_types:
            try:
                answers = dns.resolver.resolve(domain, record_type)
                results[record_type] = [str(rdata) for rdata in answers]
            except dns.resolver.NoAnswer:
                results[record_type] = []
            except dns.resolver.NXDOMAIN:
                results[record_type] = []
            except Exception as e:
                results[record_type] = []

        return json.dumps(results)

    except Exception as e:
        print(f"Error during DNS lookup for domain {domain}: {str(e)}")
        return json.dumps({"error": f"Tool failed: {str(e)}", "domain": domain})
