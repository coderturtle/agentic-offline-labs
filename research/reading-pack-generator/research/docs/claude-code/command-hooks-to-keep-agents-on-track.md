---
source: https://medium.com/%40peterphonix/using-command-hooks-to-keep-your-ai-agent-on-track-740a097c8cbc
downloaded_at: 2025-10-26T20:24:34
---

# Using Command Hooks to Keep Your AI Agent On Track

Last time, we talked about how automated testing helps control AI coding agents by turning vague instructions into clear testable requirements. Today, let’s look at another control mechanism: Intercepting the commands your AI tries to run.

Here’s the problem: AI agents like Claude Code lose context over time. They forget your project conventions, ignore your build system, and revert to generic solutions. You can remind them in prompts, but they’ll forget again after a few dozen interactions.

## The Context Rot Problem

As I detailed in the [first article of this series](/@peterphonix/why-context-engineering-is-overhyped-and-how-automation-fixes-it-c05c7e30ac58), context rot is the silent killer of AI coding productivity, that maddening phenomenon where your AI assistant progressively forgets everything you’ve taught it about your project. When working with AI coding assistants, you’ve probably noticed they:

- Forget your build setup (using raw compiler commands instead of your build tools)
- Ignore your team’s conventions (creating GitHub PRs when you use Bitbucket)
- Repeat mistakes you already corrected
- Default to generic solutions instead of your project-specific approaches

This happens because of **context rot**, a well-documented phenomenon where AI performance systematically degrades as conversations lengthen. Research from Stanford and Berkeley’s “*Lost in the Middle*” paper quantified this: Models show up to 50% performance degradation when accessing information from the middle of their context window.

For a deeper technical analysis of this phenomenon, I recommend reading [Chroma’s research on context rot](https://research.trychroma.com/context-rot), which provides comprehensive measurements across 18 different models. Their findings are sobering: Performance consistently degrades as input length increases, even for simple tasks like text retrieval and replication. The research demonstrates that this isn’t just about forgetting, it’s about how attention mechanisms distribute focus across tokens, with models showing particular sensitivity to factors like needle-question similarity, distractors, and even the structural coherence of the surrounding text. Most striking is their finding that models perform worse when context maintains logical flow versus randomly shuffled sentences, suggesting deep architectural quirks in how transformers process long sequences.

The degradation follows predictable patterns:

**Recent bias**: The AI weighs recent messages more heavily, so early instructions fade.**Token pressure**: As conversations grow, early context gets compressed or truncated.**Instruction drift**: Each clarification slightly shifts the AI’s understanding until it’s completely off-track.**Default gravity**: Without constant reinforcement, the AI gravitates back to its training defaults.

## Command Hooks: Automated Context Enforcement

Instead of repeatedly correcting the AI, why not automate those corrections? Command hooks let you intercept what the AI wants to do and redirect it automatically.

Claude Code provides hook points where you can run scripts before any command executes. These scripts can:

- Check what command the agent is about to run
- Replace it with the correct version
- Add missing flags or parameters
- Block commands that don’t fit your workflow

The key insight: This isn’t just about safety or security, it’s about maintaining control and working around the AI’s tendency to forget context. We’re compensating for a fundamental limitation of current LLM architecture.

## The Critical Gap in Claude Code’s Security Model

Claude Code’s built-in permission system, while well-intentioned, operates with the sophistication of a nightclub bouncer checking IDs at the door. The `allow`

and `deny`

arrays in *settings.json* can match patterns like `"`

or *Bash(rm:*)*"`"`

, but these are static context-blind rules that know nothing about your project's state, conventions, or current objectives. Consider a real scenario: You want to allow *Write(*.py)*"`npm install`

in development but require `npm ci`

in CI environments, or permit `git push`

only after tests pass... Claude Code's permissions can't express these nuances, they can't check if you're on the main branch, can't verify if tests are green, can't distinguish between a junior developer's exploratory command and a production deployment. Most damningly, when a command is denied, the AI receives only a terse "*permission denied*" signal with **zero guidance** about what it should have done instead. This creates a peculiar form of learned helplessness where the AI, having hit an unexplained wall, either gives up or worse, starts probing for workarounds, trying variations like a burglar testing windows after the front door proved locked. The permission system becomes a source of friction rather than education, teaching the AI what not to do without ever explaining what it should do.

## When Prompts Pretend to Be Permissions

What makes this security gap even more nuanced is recent analysis suggesting that **Claude Code’s permission system may rely more heavily on prompt engineering than traditional sandboxing**. [OutSight AI](/@outsightai/peeking-under-the-hood-of-claude-code-70f5a94a9a62), who monitored Claude Code’s API calls using a proxy, discovered that permission requests appear to be generated through specialized prompts rather than hardcoded logic. The author observed: *“To my surprise, these permissions aren’t coded. They are also generative and Claude has specific sub-prompts to ask such permissions.”* They found that Claude Code uses extensive `<system-reminder>`

tags and specialized prompts for tasks like command injection detection and permission decisions. While this finding suggests a prompt-based approach to security, it's worth noting that this analysis is based on observing API traffic rather than examining source code, and Anthropic hasn't publicly confirmed these implementation details. What we can say is that regardless of the underlying implementation, the permission system's behavior remains inflexible, it can only match static patterns without understanding context, and crucially, it provides no educational feedback when blocking commands. Whether enforced through prompts or code, the result is the same: A binary gate that teaches the AI what not to do without ever explaining what it should do instead.

## Tool calls validation

After experiencing all these limitations firsthand, watching Claude repeatedly attempt blocked commands with no understanding of why, seeing it fail to grasp context-specific requirements, and spending countless hours correcting the same mistakes that a more intelligent system could have prevented , I took the decision to build my own validation framework for tool calls validation. The goal was to fundamentally reimagine command interception as a teaching opportunity rather than mere enforcement. Built on a sophisticated event-driven architecture, it intercepts Claude Code’s hooks (*PreToolUse*) and processes them through a registry of specialized validators, each understanding different aspects of your development environment. When a command arrives, it’s not just pattern-matched, it’s analyzed. Each validator doesn’t merely check regex; It examines the command in context of your project structure, recent command history, current branch, environment variables, and even time of day if that matters to your workflow. The system maintains a rolling context window of the last 100 commands, enabling validators to detect patterns like “*the AI is trying to compile without running tests first.*” But here’s where it transcends traditional security tools: Instead of binary *allow/deny* decisions, validators can return nuanced responses. They can inject additional context (“*Add this legacy flag*”), require confirmation (“*This looks wrong and here’s why. Are you sure you want to do that?*”), suggest alternatives (“*Use this command instead of this deprecated one*”), or even modify commands in-flight. Each validator can be a specialized expert, the AST-based validator understands your code’s structure, the GitValidator knows your branching strategy, the EnvironmentValidator understands your deployment contexts. Together, they can form a council of advisors that doesn’t just guard the gates but actively guides the AI toward correct implementations.

## Static Rules vs. Dynamic Intelligence

The contrast between Claude Code’s built-in permissions and this approach mirrors the difference between a spell-checker and Grammarly, between a smoke detector and a smart home system. Where Claude Code sees `git push --force`

, the Tool Validator potentially sees "*force push on main branch after 11 PM on a Friday before a long weekend with uncommitted changes in three other developers' branches.*" This contextual awareness transforms every interaction from a binary decision into a teaching moment. When intercepting

without tests passing, it might advise: "*git commit**Run **npm test** first - all tests must pass before committing.*" This educational feedback loop means the AI doesn't just avoid mistakes, it learns your architecture, absorbs your conventions, and gradually requires less correction. The flexibility extends to sophisticated patterns: You can implement gradual permissions, time-based rules, consensus requirements (multiple validators must agree for sensitive operations), or even adaptive rules that learn from the AI's behavior. The tool validation can maintain state across sessions, building a profile of the AI's competencies and adjusting its strictness accordingly. It can integrate with external systems, checking CI/CD status, querying JIRA, validating against your documentation. This isn't just command filtering; It's embedding your entire development philosophy into an executable, teachable system.

## Architectural Blueprint for Your Own Command Control System

Building your own tool validation starts with understanding the event flow:

`Claude Code → Hook Event (JSON) → Tool Validation → Validation Decision → Allow/Block/Modify`

At its core, the validator:

**Intercepts tool calls**via*PreToolUse*hooks or any other hook if needed**Runs matching validators**based on configured rules**Returns decisions**that Claude must respect (allow, deny, ask, or inject context)**Enforces hard stops**with exit codes that prevent the AI from proceeding

## How It Works in Practice

It starts from Claude configuration in `.claude/settings.json`

:

`{`

"hooks": {

"PreToolUse": [

{

"hooks": [

{

"type": "command",

"command": "node tools/tool-validator/tool-validator.js",

"args": ["--config", "validator-rules.json"]

}

]

}

]

}

}

Every time Claude tries to run a command, the validator checks it against the rules.

Here’s a simple rule to demonstrate the concept:

`{`

"name": "enforce-gradle-build",

"description": "Redirect direct haxe commands to Gradle",

"validator": "RegexPattern",

"hookEvents": ["PreToolUse"],

"tools": ["Bash"],

"enabled": true,

"config": {

"patterns": [

{

"pattern": "(^|[;&|]|&&|\\|\\|)\\s*haxe(\\s|$)",

"action": "deny",

"message": "Direct haxe compilation forbidden. Use: ./gradlew build"

}

]

}

}

When the AI tries to use the `haxe`

command, the validator:

- Matches the pattern
- Returns a denial with the correct command
- Sets exit code 2 (which Claude interprets as a blocking error)
- Forces the AI to use Gradle instead

The beauty is that this happens automatically, every time, without relying on the AI’s memory.

Here’s another practical example:

`{`

"name": "EnforceFileTypes",

"description": "Only allow editing specific file types",

"validator": "FileExtensionValidator",

"hookEvents": ["PreToolUse"],

"tools": ["Write", "Edit", "MultiEdit", "NotebookEdit"],

"enabled": true,

"config": {

"deniedExtensions": [

".pem", ".key", ".crt", ".cer", ".env", ".pfx", ".p12", ".gpg", ".asc",

".exe", ".dll", ".so", ".dylib", ".app", ".deb", ".rpm", ".dmg", ".pkg", ".msi",

".bin", ".dat", ".class", ".pyc", ".pyo", ".o", ".a", ".lib", ".node", ".jar", ".war", ".ear",

".sh", ".bat", ".ps1", ".command",

".zip", ".tar", ".gz", ".bz2", ".7z", ".rar",

".db", ".sqlite", ".sqlite3", ".mdb", ".accdb"

],

"caseSensitive": false,

"action": "deny",

"message": "File type not allowed for modification"

}

}

This prevents the agent from accidentally modifying system libraries, or other sensitive file types.

## Building Your Own

The Registry implements a Chain of Responsibility pattern, managing validator lifecycle and orchestration. Each Validator should be stateless and focused on a single concern, implementing a common interface: `validate(command: ToolCall, context: Context): Result`

.

The Context object is your shared state manager, maintaining command history, environment details, and cross-validator communication.

- For the validation engine, choose a language with strong typing and fast startup time, Go, Rust, or compiled TypeScript are excellent choices. My Haxe implementation compiles to optimized JavaScript, achieving fast validation times.
- Structure your validators in layers: Security (check dangerous patterns) → Compliance (enforce standards) → Optimization (improve commands) → Education (add context).
- Use dependency injection to make validators testable in isolation. For rule configuration, adopt a declarative approach, JSON or YAML rules that non-developers can modify.
- Implement hot-reloading so rules update without restarting. The response formatter is critical: it must speak Claude Code's protocol exactly, setting correct exit codes (0 for allow, 2 for deny) and structuring JSON responses properly.
- Add comprehensive logging but make it optional, you want audit trails in production but not noise during development. Cache expensive operations (AST parsing, external API calls) but invalidate aggressively.
- Finally, design for extensibility from day one: Plugin architecture for custom validators, webhook support for external systems, and APIs for rule management. Remember, you're not just building a command filter, you're creating a platform for encoding and enforcing your entire development philosophy.

## Under the Hood

For those interested in building their own validation framework, understanding the tool validation’s architecture reveals key design decisions that make it both reliable and extensible.

The system follows a simple but powerful pipeline. When Claude Code triggers a hook, it sends *JSON* to stdin. The ToolValidator entry point reads this, parses it through *ToolCallParser*, then passes it to the *ValidatorRegistry*. The registry finds applicable validators based on the hook event and tool type, executes them sequentially, and stops at the first denial, a fail-secure approach borrowed from security engineering. Finally, the *ClaudeCodeAdapter* formats the response according to Claude Code’s schema and sets the appropriate exit code (0 for allow, 2 for deny).

What makes this architecture robust is its type safety. Everything is an enum:

`enum ToolName { Bash; Edit; Write; Read; ... }`

enum ValidationAction { Allow; Deny; Ask(reason); Block(reason); }

Each validator implements a simple interface, making extension trivial:

`interface IValidator {`

function validate(call: ToolCall, context: ValidationContext): ValidationResult;

}

The entire system is stateless, each invocation stands alone, preventing memory leaks or state corruption during long sessions. It compiles from pure *Haxe* to *Node* with zero runtime dependencies, keeping it lightweight and fast. This design philosophy, type-safe, extensible, fail-secure, and stateless , ensures the framework can grow with your needs while maintaining the millisecond response times crucial for keeping both you and the agent in flow.

## Extending the Framework

The framework is designed for extensibility. Adding a new validator is straightforward:

`class MyCustomValidator implements IValidator {`

public function validate(call: ToolCall, context: ValidationContext): ValidationResult {

// Validation logic here

if (shouldBlock(call)) {

return new ValidationResult(

ValidationAction.Deny,

"Custom reason for blocking"

);

}

return new ValidationResult(ValidationAction.Allow, "");

}

}

Register it in the *ValidatorRegistry*, add configuration schema, and you’re done.

## Encoding Your Team’s DNA into Validators

For deeper control, you could write validators that understand your code’s structure (work in progress) or integrate with your specific tools and workflows. Imagine validators that check if your API endpoints follow REST conventions, ensure React components follow your team’s naming patterns, or validate that CSS classes match your design system. You could create validators that check that event handlers are properly cleaned up to prevent memory leaks, or ensure that all user-facing strings are wrapped in translation functions for internationalization. The possibilities are endless. Any convention, pattern, or best practice your team follows can be encoded into a validator that teaches the AI to follow it consistently.

## Lessons Learned

After months of thinking about this system, several insights have emerged:

**1. Deterministic beats probabilistic.** No matter how good your prompts, the AI will eventually forget. Automated enforcement never forgets.

**2. Fast feedback is crucial.** The validator must be fast enough that neither you nor the AI notices the delay. Anything over 100ms breaks the flow.

**3. Clear error messages matter.** When the validator blocks something, the message must be specific enough that the AI can correct its approach immediately.

**4. Start simple, evolve gradually.** Begin with your most painful repeated corrections. Add sophistication as patterns emerge.

**5. The AI adapts.** Interestingly, after consistent correction via hooks, the AI starts to internalize patterns and makes fewer mistakes in the current session.

## The Bigger Picture

This approach represents a fundamental shift in how we work with AI coding assistants. Instead of treating the AI as a black box we plead with through prompts, we’re building **systems of control** around it.

The tool validation is part of a larger pattern I’ve been developing:

(from my previous article) Post-save hooks that enforce coding standards**Automated Code Validation**Tests that the AI cannot modify or bypass**Test Automation Guardrails****Command Interception**(this article) Pre-execution validation and correction**On-Demand Documentation**(coming next) APIs that provide context without bloating the prompt

Together, these create a comprehensive safety net that makes AI coding assistants actually reliable in production environments.

## Conclusion

Context rot isn’t a bug in AI systems, it’s a fundamental limitation of current transformer architectures. It means that no amount of prompt engineering will fully solve this problem. But we don’t need to wait for better models. By building automated systems around our AI assistants, we can work around their limitations today. The tool validation framework demonstrates that with the right infrastructure, we can transform an unreliable AI that forgets our conventions into a consistent coding partner that never deviates from our standards.

Next time, I’ll show how to build an on-demand documentation API that gives your AI precise, up-to-date project knowledge without wasting precious context tokens. To give you a preview of the documentation-driven approach we’ll be exploring, I’m sharing two reference documents I’ve created for the Claude Code hooks system:

**Claude Code Hooks — Input & Output Schemas****: **A comprehensive reference mapping every hook event’s JSON schemas, from PreToolUse permission decisions to PostToolUse validation responses. This demonstrates the structured documentation format that makes complex systems immediately implementable.

**Claude Code Tools by Hook Event Type****:** A complete matrix showing which of Claude’s 14 tools trigger which hooks, organized for quick lookup. This is the kind of practical, task-oriented documentation that transforms abstract APIs into working solutions.

These documents showcase the documentation philosophy we’ll discuss next time: Precise technical references that are both comprehensive and immediately actionable, accessible through an API able to retrieve any part on demand and cache the data intelligently. Just as the tool validation enforces conventions through code, well-structured documentation enforces understanding through clarity. When your AI can query documentation that’s this well-organized and cached for instant access, it doesn’t need to guess or hallucinate, it has the exact information it needs, when it needs it, without bloating its context window. Until then, try implementing a simple command hook for your most frustrating AI mistake. You’ll be amazed how much smoother your AI collaboration becomes when you stop fighting context rot and start working around it.