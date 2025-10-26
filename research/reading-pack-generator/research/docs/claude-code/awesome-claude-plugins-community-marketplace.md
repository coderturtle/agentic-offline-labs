---
source: https://github.com/GiladShoham/awesome-claude-plugins
downloaded_at: 2025-10-26T20:24:43
---

A curated marketplace of awesome plugins for Claude, following the [Claude Plugin Marketplace](https://docs.claude.com/en/docs/claude-code/plugin-marketplaces) specification.

This repository serves as a plugin marketplace for Claude, providing a centralized location to discover and share Claude plugins. Plugins extend Claude's capabilities and enable integration with various tools and services.

**Note:** The plugin examples and structure in this repository are based on the [official Claude Code plugin examples](https://github.com/anthropics/claude-code/tree/main/plugins).

Add this marketplace to Claude Code:

`/plugin marketplace add GiladShoham/awesome-claude-plugins`

Before publishing, you can test the marketplace locally:

`/plugin marketplace add /path/to/awesome-claude-plugins`

Then browse and install individual plugins:

`/plugin`

Install a specific plugin:

`/plugin install example-calculator@awesome-claude-plugins`

List installed marketplaces:

`/plugin marketplace list`

This marketplace follows the Claude plugin marketplace format:

`marketplace.json`

- Marketplace metadata and configuration`plugins/`

- Directory containing individual plugin directories- Each plugin is a directory containing:
`.claude-plugin/`

- Plugin configuration directory`plugin.json`

- Plugin metadata (JSON)

`hooks/`

- Lifecycle hooks`agents/`

- Agent definitions`commands/`

- Custom commands


Browse the `plugins/`

directory to discover available plugins. Each plugin includes:

**Name**: Unique identifier for the plugin**Version**: Semantic versioning**Description**: What the plugin does**Author**: Plugin maintainer information

**Calculator Plugin**(`example-calculator`

) v1.0.0 - A simple calculator plugin for performing basic arithmetic operations**Weather Plugin**(`example-weather`

) v1.2.0 - Get current weather information and forecasts for any location**Translator Plugin**(`example-translator`

) v2.0.0 - Translate text between multiple languages with high accuracy

To add your plugin to this marketplace:

-
Fork this repository

-
Create a new directory in

`plugins/`

with your plugin name:`plugins/your-plugin-name/`

-
Create the required structure:

`plugins/your-plugin-name/ ├── .claude-plugin/ # Plugin configuration directory │ └── plugin.json # Plugin metadata ├── hooks/ # Lifecycle hooks ├── agents/ # Agent definitions └── commands/ # Custom commands`

-
Fill in your

`.claude-plugin/plugin.json`

file with plugin details:

```
{
"name": "your-plugin-name",
"version": "1.0.0",
"description": "A brief description of what your plugin does",
"author": {
"name": "Your Name",
"email": "your.email@example.com"
}
}
```

-
Validate your plugin definition locally:

./validate-plugins.sh

-
Submit a pull request with your plugin


- Use semantic versioning (MAJOR.MINOR.PATCH)
- Provide clear, concise descriptions
- Ensure your plugin repository is publicly accessible
- Include proper documentation in your plugin repository

For more examples, see the [official Claude Code plugins](https://github.com/anthropics/claude-code/tree/main/plugins).

To use this marketplace with Claude:

- Configure your Claude instance to point to this marketplace
- Browse available plugins through the Claude interface
- Install plugins directly from the marketplace
- Enable/disable plugins as needed for your workflow

Refer to the [official Claude plugin documentation](https://docs.claude.com/en/docs/claude-code/plugin-marketplaces) for detailed setup instructions.

We provide tools to validate plugin definitions:

Run the validation script locally before submitting:

`./validate-plugins.sh`

This script checks:

- Valid JSON syntax
- Required fields presence
- Semantic versioning format
- Filename consistency with plugin name

All pull requests are automatically validated through GitHub Actions, which checks:

- Plugin JSON validity
- Marketplace.json validity
- No duplicate plugin names
- All marketplace references are valid

Contributions are welcome! Please read our [CONTRIBUTING.md](/GiladShoham/awesome-claude-plugins/blob/main/CONTRIBUTING.md) guidelines before submitting pull requests.

- Check existing plugins to avoid duplicates
- Ensure your plugin follows the JSON schema (see
[plugins/README.md](/GiladShoham/awesome-claude-plugins/blob/main/plugins/README.md)) - Validate your plugin definition:
`./validate-plugins.sh`

- Submit a pull request with a clear description
- Respond to any feedback during review

All pull requests are automatically validated by our CI workflow to ensure quality and consistency.

This marketplace is licensed under the MIT License. See [LICENSE](/GiladShoham/awesome-claude-plugins/blob/main/LICENSE) for details.

Individual plugins may have their own licenses - please check each plugin's repository for details.

For issues or questions:

- Open an issue in this repository
- Check the
[Claude documentation](https://docs.claude.com) - Review existing issues for similar problems

This repository is inspired by and based on the [official Claude Code plugin examples](https://github.com/anthropics/claude-code/tree/main/plugins).

Thanks to all plugin authors and contributors who help expand Claude's capabilities!