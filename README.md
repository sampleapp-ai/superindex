## 🚀 SuperIndex MCP

SuperIndex MCP is a MCP server that enables AI coding agents to retrieve latest API/SDK context for reliable code generation. Powered by Team Sampleapp.ai.

[<img alt="Install MCP Server" src="https://cursor.com/deeplink/mcp-install-dark.svg">](https://cursor.com/en/install-mcp?name=superindex&config=eyJ1cmwiOiJodHRwczovL21jcC5zdXBlcmluZGV4LmRldi9tY3AifQ==)

[<img alt="Install in VS Code" src="https://img.shields.io/badge/Install%20in%20VS%20Code-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white">](https://insiders.vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%7B%22name%22%3A%22superindex%22%2C%22command%22%3A%22npx%22%2C%22args%22%3A%5B%22mcp-remote%22%2C%22https%3A%2F%2Fmcp.superindex.dev%2Fmcp%22%5D%7D)

## 📹 Demo

<video width="800" controls>
  <source src="./public/superindex.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>

_Watch SuperIndex MCP in action with Cursor._

## Why SuperIndex MCP?

### Problems with Coding Agents today

- 🔴 **Outdated Code Generation**: AI generates Stripe payment code using deprecated v2 API methods, causing integration failures
- 🔴 **Token Intensive**: LLMs waste tokens on irrelevant documentation, requiring multiple API calls to find the right information
- 🔴 **Context Switching**: Need to leave IDE, search API/SDK docs, and manually copy-paste from multiple browser tabs to set up authentication

### Benefits of SuperIndex MCP

- **✅ Always Up-to-Date**: Get the latest API/SDK documentation and best practices, eliminating outdated code generation
- **✅ Context-Aware**: Retrieves relevant information based on your specific programming language and framework
- **✅ AI-Friendly**: Designed specifically for AI coding agents to generate reliable, production-ready code
- **✅ Zero Configuration**: Works out-of-the-box with major IDEs - no API keys or complex setup required
- **✅ Developer Productivity**: Reduce context switching between documentation sites and your IDE

## How does it work

SuperIndex MCP seamlessly integrates with your AI coding assistant. Simply mention "Use SuperIndex" in your prompts to get the latest API documentation and code examples.

### Example Usage

**Stripe Payments:**

```
Add Stripe checkout session SDK to my NextJS app. Use SuperIndex to retrieve API/SDK context.
```

**Auth0 Integration:**

```
Integrate Auth0 SDK 4.9 login button to my website. Use SuperIndex to retrieve API/SDK context.
```

**Statsig Event Logging:**

```
Integrate Statsig event logging to my website. Use SuperIndex to retrieve API/SDK context.
```

💡 **Pro Tip**: Set up user rules (see below) to automatically trigger SuperIndex without mentioning it in every prompt!

### What happens behind the scenes:

1. **🔍 API Discovery**: SuperIndex finds the company's API automatically
2. **📚 Smart Retrieval**: Gets relevant documentation based on your specific request
3. **🎯 Context-Aware**: Filters results for your programming language and framework
4. **⚡ Code Generation**: Your AI assistant generates up-to-date, working code

No more outdated examples or manual documentation searches!

## 🛠️ Install SuperIndex MCP Server

### Install in Cursor

<details>
<summary>Add this to your Cursor `mcp.json`:</summary>

```json
{
  "mcpServers": {
    "superindex": {
      "url": "https://mcp.superindex.dev/mcp",
      "headers": {}
    }
  }
}
```

</details>

### Install in VS Code

<details>
<summary>Add this to your VS Code MCP configuration:</summary>

```json
"mcp": {
  "servers": {
    "superindex": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.superindex.dev/mcp"
      ]
    }
  }
}
```

</details>

### Install in Claude Code

<details>
<summary>Run this command in Claude Code Terminal:</summary>

```bash
claude mcp add --transport http superindex https://mcp.superindex.dev/mcp
```

</details>

## 🔨 Available SuperIndex MCP Tools

- **🔍 API Discovery**: Find API IDs by company name
- **📚 Context Retrieval**: Get comprehensive API/SDK information with natural language queries

### 1. `get_api_id` Tool

Retrieves an API ID for a given company name.

**Parameters:**

- `company_name` (str): Name of the company/API provider

**Returns:** API ID string or "null" if not found

### 2. `get_api_info` Tool

Retrieves comprehensive API information based on user queries.

**Parameters:**

- `api_id` (str): The API identifier
- `user_query` (str): Natural language query about the API
- `language` (str): Programming language (e.g., "Python", "JavaScript")
- `framework` (str): Framework or library (e.g., "requests", "axios")
- `top_k` (int, optional): Number of results to return (default: 10)

**Returns:** Markdown-formatted API information

## Adding New Tools

To add new MCP tools:

1. **Implement the tool function** in `tools.py`
2. **Register the tool** in `server.py` using the `@mcp.tool()` decorator
3. **Update** documentation

## Add a User Rule to Cursor (Recommended)

Instead of typing use superindex in every prompt, you can set up a user rule in Cursor Settings > Rules. With this rule, Superindex automatically loads the docs whenever your prompt matches. You can also expand the match text to cover more cases.

```
[[calls]]
match = "code examples, setup, configuration, api docs, sdk docs"
tool  = "superindex"
```

### Requirements

- Python 3.12 or higher
- Cursor, Claude Code, VSCode, Windsurf or another MCP Client
- SuperIndex API Key (Optional. For higher rate limit. Coming soon.)

## Join our community

- 📢 Follow us on X for the latest news and updates
- 🌐 Visit our Website
- 💬 Join our Discord Community

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/sampleapp-ai/superindex/issues)

**Made with ❤️ by Team Sampleapp.ai**
