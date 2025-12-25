import anthropic
import csv
import os

client = anthropic.Anthropic(api_key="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")

# Read support tickets
def get_support_tickets():
    tickets = []
    with open('support_tickets.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            tickets.append(row)
    return tickets

# Main agent function
def run_agent(question):
    # Get the support ticket data
    tickets = get_support_tickets()
    tickets_text = "\n".join([f"Ticket {t['ticket_id']}: {t['client_name']} - {t['issue']} ({t['date']})" for t in tickets])
    
    # Create context for Claude
    context = f"""You are a support AI agent that helps diagnose client data sync issues.
    
Support Tickets:
{tickets_text}

Note: In a production system, I would also query the ProTech API at https://ux365prodapi.azurewebsites.net/swagger/ui/index to check actual data state. For this demo, use the ticket information to provide helpful diagnostic guidance.

Question: {question}"""
    
    # Call Claude
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": context}]
    )
    
    return message.content[0].text

# Run it
if __name__ == "__main__":
    user_question = input("Ask me about client data issues: ")
    response = run_agent(user_question)
    print("\n" + response)