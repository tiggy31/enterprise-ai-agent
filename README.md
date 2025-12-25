cat > README.md << 'EOF'
# Enterprise AI Support Agent

AI agent that diagnoses client data sync issues by analyzing support tickets and referencing production API data.

## What it does
- Reads support ticket data (CSV)
- References ProTech API architecture (https://ux365prodapi.azurewebsites.net/swagger/ui/index)
- Uses Claude API to provide intelligent diagnostic guidance

## Built with
- Python 3.9
- Anthropic Claude API
- CSV data integration

## Run it
```bash
python agent.py
```

Example question: "Why isn't ACME Corp seeing their member data?"
EOF