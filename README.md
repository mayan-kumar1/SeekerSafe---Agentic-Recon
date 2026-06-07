# SeekerSafe - Agentic Recon

## Overview

SeekerSafe is a serverless domain security assessment system built on Azure Functions that exposes a REST API endpoint to trigger an AI agent for autonomous, comprehensive domain reconnaissance on demand.

## Key Features

### Serverless Architecture
Built on Azure Functions, the system provides a scalable, cost-effective infrastructure for domain security assessments. The REST API endpoint enables easy integration with external security workflows and monitoring tools.

### Single-Agent Pipeline with Multiple Tools
An intelligent AI agent is equipped with multiple reconnaissance tools that work in concert to gather and synthesize threat intelligence:

- **VirusTotal Integration** - Access malware and security analysis data for domains
- **WHOIS Lookup** - Retrieve domain registration and ownership information
- **DNS Records Analysis** - Query and analyze DNS configurations

### Synthesized Risk Intelligence
The agent aggregates signals from all reconnaissance tools to produce a structured risk report that includes:

- Malware statistics and threat indicators
- Domain age and registration history
- DNS configuration analysis
- Comprehensive security assessment

## Architecture

The system follows a layered architecture:

1. **API Layer** - Azure Functions HTTP trigger exposing REST endpoints
2. **Agent Layer** - AI agent orchestrating reconnaissance workflows
3. **Tools Layer** - Integration modules for external security data sources
4. **Processing Layer** - Threat intelligence synthesis and risk scoring

## Getting Started

### Prerequisites

- Python 3.11+
- Azure Functions Core Tools
- Virtual environment

### Installation

1. Clone the repository
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

### Running Locally

Start the Azure Functions host:
```
func host start
```

The API will be available at `http://localhost:7071`

## Project Structure

```
.
├── function_app.py          # Main Azure Functions application
├── master_agent.py          # AI agent implementation
├── config.py                # Configuration management
├── requirements.txt         # Python dependencies
├── host.json               # Azure Functions host configuration
├── local.settings.json     # Local development settings
├── pyproject.toml          # Project metadata
├── tools/
│   ├── __init__.py
│   └── recon_tools.py      # Reconnaissance tool implementations
└── README.md
```

## Technologies Used

- **Azure Functions** - Serverless compute platform
- **Python** - Primary development language
- **AI Agent Framework** - Agent orchestration and tool management
- **External APIs** - VirusTotal, WHOIS, DNS services

## API Endpoints

### Domain Assessment

Submit a domain for security assessment:

```
POST /api/assess-domain
Content-Type: application/json

{
  "domain": "example.com"
}
```

Response includes threat intelligence and risk assessment.

## Configuration

Configuration is managed through `config.py` and `local.settings.json`. Update these files with your API keys and service credentials before deployment.

## Deployment

Deploy to Azure using Azure Functions Core Tools or Azure DevOps:

```
func azure functionapp publish <YOUR_FUNCTION_APP_NAME>
```

## Contributing

Contributions are welcome. Please ensure all code follows the project conventions and includes appropriate testing.

## License

[Your License Here]
