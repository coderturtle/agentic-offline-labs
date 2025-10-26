---
source: https://help.figma.com/hc/en-us/articles/32132100833559-Guide-to-the-Figma-MCP-server
downloaded_at: 2025-10-26T20:24:40
---

🚧 The Figma MCP server is currently in [open beta](https://help.figma.com/hc/en-us/articles/4406787442711). Some functions and settings may not yet be available. The feature may change and you may experience bugs or performance issues during the beta period. Usage guidelines and rate limits will be announced when our MCP server is generally available.

Before you start

Who can use this feature


Available on a [Dev or Full seat](https://help.figma.com/hc/en-us/articles/27468498501527-Updates-to-Figma-s-pricing-seats-and-billing-experience#h_01JCPBM8X2MBEXTABDM92HWZG4) on the [Professional, Organization, or Enterprise plans](https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features)


You must use a code editor or application that supports MCP servers (i.e. VS Code, Cursor, Windsurf, Claude Code)

The Figma MCP server helps developers implement designs quickly and accurately by providing important context to AI agents that generate code from Figma design and Make files. The tools within Figma’s MCP server bring additional context from Figma into your workflow, so your code doesn't just match your existing systems, but your design, too.

MCP servers are part of a standardized interface for AI agents to interact with data sources using the [Model Context Protocol](https://modelcontextprotocol.io/introduction).

[Learn more about the Figma MCP server and bringing Figma into your workflow →](https://www.figma.com/blog/introducing-figmas-dev-mode-mcp-server/)

With the server enabled, you can:

-
**Generate code from selected frames**Select a Figma frame and turn it into code. Great for product teams building new flows or iterating on app features.

-
**Extract design context**Pull in variables, components, and layout data directly into your IDE. This is especially useful for design systems and component-based workflows.

-
**Retrieve Make resources**[Gather code resources from Make files](https://developers.figma.com/docs/figma-mcp-server/bringing-make-context-to-your-agent/)and provide them to the LLM as context. This can help as you move from prototype to production application. -
**Keep your design system components consistent with Code Connect**Boost output quality by reusing your actual components. Code Connect keeps your generated code consistent with your codebase.


**Note:** This is a general overview for approaching the Figma MCP server. For implementation details and code samples, see the [Figma MCP server developer documentation.](https://developers.figma.com/docs/figma-mcp-server)

## Set up the MCP server

You can connect the Figma MCP server in two ways:

-
: Runs locally through the**Desktop MCP server**[Figma desktop app.](https://www.figma.com/downloads) -
: Connects directly to Figma’s hosted endpoint at**Remote MCP server**`https://mcp.figma.com/mcp`

.

### Enable the desktop MCP server

Open the

[Figma desktop app](https://www.figma.com/downloads/)and make sure you've[updated to the latest version](https://help.figma.com/hc/en-us/articles/5601429983767-Guide-to-the-Figma-desktop-app#h_01HE5QD60DG6FEEDTZVJYM82QW).Create or open a Figma Design file.

In the toolbar at the bottom, toggle to

[Dev Mode](https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode)or use the keyboard shortcut`Shift``D`.In the

**MCP server**section of the inspect panel, click**Enable desktop MCP server**.

A confirmation message appears at the bottom of the window once the server is running.

The server runs locally at `http://127.0.0.1:3845/mcp`

. Keep this address handy for your configuration file in the next step.

### Connect the MCP server to your editor

Follow instructions for your specific editor to connect to the Figma MCP server, either locally or remotely:

Client |
Desktop server support |
Remote server support |
|

[Android Studio](https://developer.android.com/studio/gemini/add-mcp-server)[Claude Code](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/#claude-code)[Codex by OpenAI](https://developers.openai.com/codex/mcp#connect-codex-to-a-mcp-server)[Cursor](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/#cursor)[Gemini CLI](https://github.com/figma/figma-gemini-cli-extension)[Kiro](https://kiro.dev/docs/mcp/servers/#remote-mcp-servers)[Openhands](https://docs.all-hands.dev/usage/mcp)[Replit](https://blog.replit.com/everything-you-need-to-know-about-mcp)[VS Code](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/#vs-code)[Warp](https://docs.warp.dev/knowledge-and-collaboration/mcp#adding-an-mcp-server)**Tip:** For the latest list of supported editors and clients, check out our [MCP Catalog](https://www.figma.com/mcp-catalog).

## Prompt your MCP client

The Figma MCP server introduces a set of tools that help LLMs translate designs in Figma. Once connected, you can prompt your MCP client to access a specific design node.

There are two ways to provide Figma design context to your AI client:

### Selection-based (desktop server only)

- Select a frame or layer inside Figma using the desktop app.
- Prompt your client to help you implement your current selection.

### Link-based

- Copy the link to a frame or layer in Figma.
- Prompt your client to help you implement the design at the selected URL.

**Note:** Your client won’t be able to navigate to the selected URL, but it will extract the node-id that is required for the MCP server to identify which object to return information about.

### Tools and usage suggestions

The Figma MCP server includes several tools that help your AI assistant generate, adapt, and align code with your designs. Each tool supports different workflows, from producing code to mapping components or retrieving design tokens. To learn more about available tools and usage suggestions, see the [Figma MCP server developer documentation.](https://developers.figma.com/docs/figma-mcp-server)

As you use the Figma MCP server, you may see a popup inside Figma asking you for feedback. To give us feedback, [please use this form](https://form.asana.com/?k=jMdFq_1SBUOyh8_k3q76QA&d=10497086658021).

## Register your MCP client

This section isn't related to using the Figma MCP server.

During the beta, we’re collecting MCP client requests. If you're developing an MCP client that you want to submit to Figma, please register the client using [this form](https://form.asana.com/?k=kBG-ejRQTdY8x_H6a4vM3Q&d=10497086658021). Our team will review submissions and reach out when we’re ready to onboard new clients.