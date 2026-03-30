# Power Apps AI Agent

A CLI-based AI agent to assist Power Apps developers with day-to-day tasks.

## Features
- **Formula Generation**: `python run.py formula generate "Your task here"`
- **Formula Explanation**: `python run.py formula explain "Your formula here"`
- **Error Troubleshooting**: `python run.py troubleshoot "Your error message here"`
- **Best Practices Advice**: `python run.py advice "Your scenario here"`

## Setup
1. **Clone the repository.**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up your API Key**:
   - Rename `.env.example` to `.env`.
   - Add your Google Gemini API key to `GEMINI_API_KEY`.

## Usage Examples
```bash
# Generate a formula to filter a gallery
python run.py formula generate "Filter a gallery named 'Gallery1' where the 'Status' column is 'Completed'"

# Explain a complex formula
python run.py formula explain "Lookup(Accounts, AccountID = ThisItem.AccountID).AccountName"

# Troubleshooting an error
python run.py troubleshoot "The requested resource was not found"

# Get advice on responsiveness
python run.py advice "How can I make my app responsive across different screen sizes?"
```
