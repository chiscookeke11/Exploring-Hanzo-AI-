# Terminal AI Assistant with Python and Hanzo AI

A lightweight AI-powered terminal assistant built with Python and the [Hanzo AI API](https://hanzo.ai).

The project demonstrates how to interact with a large language model directly from the command line. You can use it to explain errors, summarize text, simplify complex concepts, and process input from files or standard input.

It includes two implementations:

- **`hx_one.py`** – A simple version that accepts text, files, or piped input and sends it to Hanzo AI for explanation.
- **`hx.py`** – An advanced command-line interface with multiple commands, configurable models, and token limits.

## Features

- Explain error messages, logs, and technical concepts.
- Summarize documents and text.
- Explain complex topics in simple language.
- Read input directly from files.
- Accept piped input from other terminal commands.
- Configure the AI model and maximum response tokens.
- Handle API errors and network exceptions.
- Keep API credentials in environment variables.

## Tech Stack

- **Python** – Application logic.
- **Hanzo AI** – Language model API.
- **Requests** – HTTP requests to the API.
- **python-dotenv** – Environment variable management.
- **Argparse** – Command-line argument parsing.

## Project Structure

```text
terminal-ai-assistant/
│
├── hx_one.py          # Simple terminal assistant
├── hx.py              # Advanced CLI assistant
├── .env               # API credentials
├── .gitignore         # Files excluded from Git
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd terminal-ai-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows (Command Prompt):**

```bash
venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install requests python-dotenv
```

Alternatively, if you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
HANZO_API_KEY=your_hanzo_api_key
```

Replace `your_hanzo_api_key` with your actual Hanzo API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

## Usage

### Option 1: Simple Assistant (`hx_one.py`)

The simple implementation accepts different forms of input.

**Explain a message:**

```bash
python hx_one.py "TypeError: unsupported operand type(s)"
```

**Explain an error log:**

```bash
python hx_one.py error.log
```

**Use piped input:**

```bash
type error.log | python hx_one.py
```

On Linux or macOS:

```bash
cat error.log | python hx_one.py
```

### Option 2: Advanced Assistant (`hx.py`)

The advanced implementation provides separate commands for different tasks.

**View available commands:**

```bash
python hx.py --help
```

**1. Explain**

Use `explain` to understand errors, logs, or technical information.

```bash
python hx.py explain error.log
```

You can also pass text directly:

```bash
python hx.py explain "What does a 404 error mean?"
```

**2. TLDR**

Use `tldr` to get a shorter version of a document or text.

```bash
python hx.py tldr readme.md
```

**3. ELI5**

Use `eli5` to explain complex topics in simple language.

```bash
python hx.py eli5 "What is machine learning?"
```

**4. Piped input**

You can pipe content from another terminal command into the assistant.

```bash
type error.log | python hx.py explain
```

On Linux or macOS:

```bash
cat error.log | python hx.py explain
```

## Customizing the Model

The advanced implementation allows you to specify the model used for a request.

```bash
python hx.py explain error.log --model enso
```

You can also configure the maximum number of response tokens:

```bash
python hx.py explain error.log --max-tokens 1000
```

Both options can be combined:

```bash
python hx.py explain error.log --model enso --max-tokens 1000
```

## How It Works

The assistant follows a straightforward process:

1. **Accept input:** The application receives text from a command-line argument, a file, or standard input.
2. **Select a task:** The advanced version uses commands such as `explain`, `tldr`, and `eli5` to determine the task.
3. **Prepare the prompt:** Each command uses a system prompt that guides how Hanzo AI should respond.
4. **Send the request:** Python sends an authenticated HTTP POST request to the Hanzo chat completions endpoint.
5. **Display the response:** The application extracts the generated message and prints it in the terminal.

### Hanzo API Integration

The application communicates with the following endpoint:

```text
https://api.hanzo.ai/v1/chat/completions
```

It sends a request containing the selected model, token limit, and conversation messages.

The API key is passed through the Authorization header:

```python
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
```

The response is then extracted from the API's chat completion response.

## Key Concepts Demonstrated

This project is also a practical exercise in several Python concepts:

- Working with environment variables.
- Making HTTP requests to external APIs.
- Handling exceptions and API errors.
- Reading files with `pathlib`.
- Processing command-line arguments with `sys.argv`.
- Building command-line interfaces with `argparse`.
- Using functions to organize application logic.
- Working with standard input and output.
- Designing reusable prompts for language models.

## Troubleshooting

**Missing API key**

Make sure your `.env` file exists and contains:

```env
HANZO_API_KEY=your_hanzo_api_key
```

**Module not found**

Install the project dependencies:

```bash
pip install requests python-dotenv
```

**API request errors**

Check that your API key is valid, your internet connection is available, and the requested model is supported by your Hanzo API account.

**Command not recognized**

Run the help command to see the available commands and options:

```bash
python hx.py --help
```

## Security

- Keep API credentials in `.env`.
- Add `.env` and your virtual environment directory to `.gitignore`.
- Do not hardcode API keys in your Python files.
- Avoid uploading logs or documents containing sensitive information to an external AI service without considering their contents.

## Future Improvements

Some ideas for extending the project:

- Add interactive chat sessions.
- Support conversation history.
- Add more specialized commands.
- Support configurable system prompts.
- Add streaming responses.
- Improve terminal output with formatting and syntax highlighting.

## Author

**Okeke Chinedu Emmanuel**

Software Engineer | AI/ML Engineer | Open Source Contributor

- Portfolio: https://www.okekechinedu.xyz/
- GitHub: https://github.com/chiscookeke11
- X: https://x.com/Chisco_js

---

Built as a hands-on project to explore Python, command-line applications, and integrating AI models with the Hanzo API.
