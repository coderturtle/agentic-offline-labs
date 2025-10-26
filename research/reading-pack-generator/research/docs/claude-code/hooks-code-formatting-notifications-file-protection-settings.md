---
source: https://docs.anthropic.com/en/docs/claude-code/settings
downloaded_at: 2025-10-26T20:24:32
---

`/config`

command when using the interactive REPL, which opens a tabbed Settings interface where you can view status information and modify configuration options.
## Settings files

The`settings.json`

file is our official mechanism for configuring Claude
Code through hierarchical settings:
**User settings**are defined in`~/.claude/settings.json`

and apply to all projects.**Project settings**are saved in your project directory:`.claude/settings.json`

for settings that are checked into source control and shared with your team`.claude/settings.local.json`

for settings that are not checked in, useful for personal preferences and experimentation. Claude Code will configure git to ignore`.claude/settings.local.json`

when it is created.

- For enterprise deployments of Claude Code, we also support
**enterprise managed policy settings**. These take precedence over user and project settings. System administrators can deploy policies to:- macOS:
`/Library/Application Support/ClaudeCode/managed-settings.json`

- Linux and WSL:
`/etc/claude-code/managed-settings.json`

- Windows:
`C:\ProgramData\ClaudeCode\managed-settings.json`


- macOS:
- Enterprise deployments can also configure
**managed MCP servers**that override user-configured servers. See[Enterprise MCP configuration](/en/docs/claude-code/mcp#enterprise-mcp-configuration):- macOS:
`/Library/Application Support/ClaudeCode/managed-mcp.json`

- Linux and WSL:
`/etc/claude-code/managed-mcp.json`

- Windows:
`C:\ProgramData\ClaudeCode\managed-mcp.json`


- macOS:

Example settings.json

### Available settings

`settings.json`

supports a number of options:
| Key | Description | Example |
|---|---|---|
`apiKeyHelper` | Custom script, to be executed in `/bin/sh` , to generate an auth value. This value will be sent as `X-Api-Key` and `Authorization: Bearer` headers for model requests | `/bin/generate_temp_api_key.sh` |
`cleanupPeriodDays` | How long to locally retain chat transcripts based on last activity date (default: 30 days) | `20` |
`env` | Environment variables that will be applied to every session | `{"FOO": "bar"}` |
`includeCoAuthoredBy` | Whether to include the `co-authored-by Claude` byline in git commits and pull requests (default: `true` ) | `false` |
`permissions` | See table below for structure of permissions. | |
`hooks` | Configure custom commands to run before or after tool executions. See
|

`{"PreToolUse": {"Bash": "echo 'Running command...'"}}`

`disableAllHooks`

[hooks](hooks)`true`

`model`

`"claude-sonnet-4-5-20250929"`

`statusLine`

[statusLine documentation](statusline)`{"type": "command", "command": "~/.claude/statusline.sh"}`

`outputStyle`

[output styles documentation](output-styles)`"Explanatory"`

`forceLoginMethod`

`claudeai`

to restrict login to Claude.ai accounts, `console`

to restrict login to Claude Console (API usage billing) accounts`claudeai`

`forceLoginOrgUUID`

`forceLoginMethod`

to be set`"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"`

`enableAllProjectMcpServers`

`.mcp.json`

files`true`

`enabledMcpjsonServers`

`.mcp.json`

files to approve`["memory", "github"]`

`disabledMcpjsonServers`

`.mcp.json`

files to reject`["filesystem"]`

`useEnterpriseMcpConfigOnly`

[Enterprise MCP configuration](/en/docs/claude-code/mcp#enterprise-mcp-configuration)`true`

`allowedMcpServers`

[Enterprise MCP configuration](/en/docs/claude-code/mcp#enterprise-mcp-configuration)`[{ "serverName": "github" }]`

`deniedMcpServers`

[Enterprise MCP configuration](/en/docs/claude-code/mcp#enterprise-mcp-configuration)`[{ "serverName": "filesystem" }]`

`awsAuthRefresh`

`.aws`

directory (see [advanced credential configuration](/en/docs/claude-code/amazon-bedrock#advanced-credential-configuration))`aws sso login --profile myprofile`

`awsCredentialExport`

[advanced credential configuration](/en/docs/claude-code/amazon-bedrock#advanced-credential-configuration))`/bin/generate_aws_grant.sh`

### Permission settings

| Keys | Description | Example |
|---|---|---|
`allow` | Array of
Note: Bash rules use prefix matching, not regex |

`[ "Bash(git diff:*)" ]`

`ask`

[permission rules](/en/docs/claude-code/iam#configuring-permissions)to ask for confirmation upon tool use.`[ "Bash(git push:*)" ]`

`deny`

[permission rules](/en/docs/claude-code/iam#configuring-permissions)to deny tool use. Use this to also exclude sensitive files from Claude Code access.**Note:**Bash patterns are prefix matches and can be bypassed (see[Bash permission limitations](/en/docs/claude-code/iam#tool-specific-permission-rules))`[ "WebFetch", "Bash(curl:*)", "Read(./.env)", "Read(./secrets/**)" ]`

`additionalDirectories`

[working directories](iam#working-directories)that Claude has access to`[ "../docs/" ]`

`defaultMode`

[permission mode](iam#permission-modes)when opening Claude Code`"acceptEdits"`

`disableBypassPermissionsMode`

`"disable"`

to prevent `bypassPermissions`

mode from being activated. This disables the `--dangerously-skip-permissions`

command-line flag. See [managed policy settings](iam#enterprise-managed-policy-settings)`"disable"`

### Sandbox settings

Configure advanced sandboxing behavior. Sandboxing isolates bash commands from your filesystem and network. See[Sandboxing](/en/docs/claude-code/sandboxing)for details.

**Filesystem and network restrictions**are configured via Read, Edit, and WebFetch permission rules, not via these sandbox settings.

| Keys | Description | Example |
|---|---|---|
`enabled` | Enable bash sandboxing (macOS/Linux only). Default: false | `true` |
`autoAllowBashIfSandboxed` | Auto-approve bash commands when sandboxed. Default: true | `true` |
`excludedCommands` | Commands that should run outside of the sandbox | `["git", "docker"]` |
`network.allowUnixSockets` | Unix socket paths accessible in sandbox (for SSH agents, etc.) | `["~/.ssh/agent-socket"]` |
`network.allowLocalBinding` | Allow binding to localhost ports (MacOS only). Default: false | `true` |
`network.httpProxyPort` | HTTP proxy port used if you wish to bring your own proxy. If not specified, Claude will run its own proxy. | `8080` |
`network.socksProxyPort` | SOCKS5 proxy port used if you wish to bring your own proxy. If not specified, Claude will run its own proxy. | `8081` |
`enableWeakerNestedSandbox` | Enable weaker sandbox for unprivileged Docker environments (Linux only). Reduces security. Default: false | `true` |

**Configuration example:**

**Filesystem access**is controlled via Read/Edit permissions:

- Read deny rules block file reads in sandbox
- Edit allow rules permit file writes (in addition to the defaults, e.g. the current working directory)
- Edit deny rules block writes within allowed paths

**Network access**is controlled via WebFetch permissions:

- WebFetch allow rules permit network domains
- WebFetch deny rules block network domains

### Settings precedence

Settings are applied in order of precedence (highest to lowest):-
**Enterprise managed policies**(`managed-settings.json`

)- Deployed by IT/DevOps
- Cannot be overridden

-
**Command line arguments**- Temporary overrides for a specific session

-
**Local project settings**(`.claude/settings.local.json`

)- Personal project-specific settings

-
**Shared project settings**(`.claude/settings.json`

)- Team-shared project settings in source control

-
**User settings**(`~/.claude/settings.json`

)- Personal global settings


### Key points about the configuration system

**Memory files (CLAUDE.md)**: Contain instructions and context that Claude loads at startup**Settings files (JSON)**: Configure permissions, environment variables, and tool behavior**Slash commands**: Custom commands that can be invoked during a session with`/command-name`

**MCP servers**: Extend Claude Code with additional tools and integrations**Precedence**: Higher-level configurations (Enterprise) override lower-level ones (User/Project)**Inheritance**: Settings are merged, with more specific settings adding to or overriding broader ones

### System prompt availability

Unlike for claude.ai, we do not publish Claude Code’s internal system prompt on this website. Use CLAUDE.md files or

`--append-system-prompt`

to add custom instructions to Claude Code’s behavior.### Excluding sensitive files

To prevent Claude Code from accessing files containing sensitive information (e.g., API keys, secrets, environment files), use the`permissions.deny`

setting in your `.claude/settings.json`

file:
`ignorePatterns`

configuration. Files matching these patterns will be completely invisible to Claude Code, preventing any accidental exposure of sensitive data.
## Subagent configuration

Claude Code supports custom AI subagents that can be configured at both user and project levels. These subagents are stored as Markdown files with YAML frontmatter:**User subagents**:`~/.claude/agents/`

- Available across all your projects**Project subagents**:`.claude/agents/`

- Specific to your project and can be shared with your team

[subagents documentation](/en/docs/claude-code/sub-agents).

## Plugin configuration

Claude Code supports a plugin system that lets you extend functionality with custom commands, agents, hooks, and MCP servers. Plugins are distributed through marketplaces and can be configured at both user and repository levels.### Plugin settings

Plugin-related settings in`settings.json`

:
`enabledPlugins`


Controls which plugins are enabled. Format: `"plugin-name@marketplace-name": true/false`

**Scopes**:

**User settings**(`~/.claude/settings.json`

): Personal plugin preferences**Project settings**(`.claude/settings.json`

): Project-specific plugins shared with team**Local settings**(`.claude/settings.local.json`

): Per-machine overrides (not committed)

**Example**:

`extraKnownMarketplaces`


Defines additional marketplaces that should be made available for the repository. Typically used in repository-level settings to ensure team members have access to required plugin sources.
**When a repository includes**:

`extraKnownMarketplaces`

- Team members are prompted to install the marketplace when they trust the folder
- Team members are then prompted to install plugins from that marketplace
- Users can skip unwanted marketplaces or plugins (stored in user settings)
- Installation respects trust boundaries and requires explicit consent

**Example**:

**Marketplace source types**:

`github`

: GitHub repository (uses`repo`

)`git`

: Any git URL (uses`url`

)`directory`

: Local filesystem path (uses`path`

, for development only)

### Managing plugins

Use the`/plugin`

command to manage plugins interactively:
- Browse available plugins from marketplaces
- Install/uninstall plugins
- Enable/disable plugins
- View plugin details (commands, agents, hooks provided)
- Add/remove marketplaces

[plugins documentation](/en/docs/claude-code/plugins).

## Environment variables

Claude Code supports the following environment variables to control its behavior:All environment variables can also be configured in

[. This is useful as a way to automatically set environment variables for each session, or to roll out a set of environment variables for your whole team or organization.](#available-settings)`settings.json`

| Variable | Purpose |
|---|---|
`ANTHROPIC_API_KEY` | API key sent as `X-Api-Key` header, typically for the Claude SDK (for interactive usage, run `/login` ) |
`ANTHROPIC_AUTH_TOKEN` | Custom value for the `Authorization` header (the value you set here will be prefixed with `Bearer ` ) |
`ANTHROPIC_CUSTOM_HEADERS` | Custom headers you want to add to the request (in `Name: Value` format) |
`ANTHROPIC_DEFAULT_HAIKU_MODEL` | See
|

`ANTHROPIC_DEFAULT_OPUS_MODEL`

[Model configuration](/en/docs/claude-code/model-config#environment-variables)`ANTHROPIC_DEFAULT_SONNET_MODEL`

[Model configuration](/en/docs/claude-code/model-config#environment-variables)`ANTHROPIC_MODEL`

[Model Configuration](/en/docs/claude-code/model-config#environment-variables))`ANTHROPIC_SMALL_FAST_MODEL`

[Haiku-class model for background tasks](/en/docs/claude-code/costs)`ANTHROPIC_SMALL_FAST_MODEL_AWS_REGION`

`AWS_BEARER_TOKEN_BEDROCK`

[Bedrock API keys](https://aws.amazon.com/blogs/machine-learning/accelerate-ai-development-with-amazon-bedrock-api-keys/))`BASH_DEFAULT_TIMEOUT_MS`

`BASH_MAX_OUTPUT_LENGTH`

`BASH_MAX_TIMEOUT_MS`

`CLAUDE_BASH_MAINTAIN_PROJECT_WORKING_DIR`

`CLAUDE_CODE_API_KEY_HELPER_TTL_MS`

`apiKeyHelper`

)`CLAUDE_CODE_CLIENT_CERT`

`CLAUDE_CODE_CLIENT_KEY_PASSPHRASE`

`CLAUDE_CODE_CLIENT_KEY`

`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`

`DISABLE_AUTOUPDATER`

, `DISABLE_BUG_COMMAND`

, `DISABLE_ERROR_REPORTING`

, and `DISABLE_TELEMETRY`

`CLAUDE_CODE_DISABLE_TERMINAL_TITLE`

`1`

to disable automatic terminal title updates based on conversation context`CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL`

`CLAUDE_CODE_MAX_OUTPUT_TOKENS`

`CLAUDE_CODE_SKIP_BEDROCK_AUTH`

`CLAUDE_CODE_SKIP_VERTEX_AUTH`

`CLAUDE_CODE_SUBAGENT_MODEL`

[Model configuration](/en/docs/claude-code/model-config)`CLAUDE_CODE_USE_BEDROCK`

[Bedrock](/en/docs/claude-code/amazon-bedrock)`CLAUDE_CODE_USE_VERTEX`

[Vertex](/en/docs/claude-code/google-vertex-ai)`DISABLE_AUTOUPDATER`

`1`

to disable automatic updates. This takes precedence over the `autoUpdates`

configuration setting.`DISABLE_BUG_COMMAND`

`1`

to disable the `/bug`

command`DISABLE_COST_WARNINGS`

`1`

to disable cost warning messages`DISABLE_ERROR_REPORTING`

`1`

to opt out of Sentry error reporting`DISABLE_NON_ESSENTIAL_MODEL_CALLS`

`1`

to disable model calls for non-critical paths like flavor text`DISABLE_PROMPT_CACHING`

`1`

to disable prompt caching for all models (takes precedence over per-model settings)`DISABLE_PROMPT_CACHING_HAIKU`

`1`

to disable prompt caching for Haiku models`DISABLE_PROMPT_CACHING_OPUS`

`1`

to disable prompt caching for Opus models`DISABLE_PROMPT_CACHING_SONNET`

`1`

to disable prompt caching for Sonnet models`DISABLE_TELEMETRY`

`1`

to opt out of Statsig telemetry (note that Statsig events do not include user data like code, file paths, or bash commands)`HTTP_PROXY`

`HTTPS_PROXY`

`MAX_MCP_OUTPUT_TOKENS`

`MAX_THINKING_TOKENS`

[extended thinking](/en/docs/build-with-claude/extended-thinking)and set the token budget for the thinking process. Extended thinking improves performance on complex reasoning and coding tasks but impacts[prompt caching efficiency](/en/docs/build-with-claude/prompt-caching#caching-with-thinking-blocks). Disabled by default.`MCP_TIMEOUT`

`MCP_TOOL_TIMEOUT`

`NO_PROXY`

`SLASH_COMMAND_TOOL_CHAR_BUDGET`

[SlashCommand tool](/en/docs/claude-code/slash-commands#slashcommand-tool)(default: 15000)`USE_BUILTIN_RIPGREP`

`0`

to use system-installed `rg`

intead of `rg`

included with Claude Code`VERTEX_REGION_CLAUDE_3_5_HAIKU`

`VERTEX_REGION_CLAUDE_3_5_SONNET`

`VERTEX_REGION_CLAUDE_3_7_SONNET`

`VERTEX_REGION_CLAUDE_4_0_OPUS`

`VERTEX_REGION_CLAUDE_4_0_SONNET`

`VERTEX_REGION_CLAUDE_4_1_OPUS`

## Tools available to Claude

Claude Code has access to a set of powerful tools that help it understand and modify your codebase:| Tool | Description | Permission Required |
|---|---|---|
Bash | Executes shell commands in your environment | Yes |
Edit | Makes targeted edits to specific files | Yes |
Glob | Finds files based on pattern matching | No |
Grep | Searches for patterns in file contents | No |
NotebookEdit | Modifies Jupyter notebook cells | Yes |
NotebookRead | Reads and displays Jupyter notebook contents | No |
Read | Reads the contents of files | No |
SlashCommand | Runs a
|

**Task****TodoWrite****WebFetch****WebSearch****Write**`/allowed-tools`

or in [permission settings](/en/docs/claude-code/settings#available-settings). Also see

[Tool-specific permission rules](/en/docs/claude-code/iam#tool-specific-permission-rules).

### Extending tools with hooks

You can run custom commands before or after any tool executes using[Claude Code hooks](/en/docs/claude-code/hooks-guide). For example, you could automatically run a Python formatter after Claude modifies Python files, or prevent modifications to production configuration files by blocking Write operations to certain paths.

## See also

[Identity and Access Management](/en/docs/claude-code/iam#configuring-permissions)- Learn about Claude Code’s permission system[IAM and access control](/en/docs/claude-code/iam#enterprise-managed-policy-settings)- Enterprise policy management[Troubleshooting](/en/docs/claude-code/troubleshooting#auto-updater-issues)- Solutions for common configuration issues