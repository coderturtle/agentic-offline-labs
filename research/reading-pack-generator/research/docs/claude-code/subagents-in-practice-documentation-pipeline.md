---
source: https://medium.com/%40richardhightower/claude-code-sub-agents-build-a-documentation-pipeline-in-minutes-not-weeks-c0f8f943d1d5
downloaded_at: 2025-10-26T20:24:32
---

# Claude Code Sub-Agents: Build a Documentation Pipeline in Minutes, Not Weeks

## Claude Code Sub-Agents: Build a Documentation Pipeline in Minutes, Not Days, or Weeks

Seven AI agents just built my entire documentation pipeline without writing a single line of code. Here’s how you can do it too.

## The Problem That Started Everything

You know the pain: Markdown files with Mermaid diagrams that stakeholders can’t view. Management wants Word docs for tracking changes. Everyone needs PDFs. Converting between formats triggers UTF-8 errors that break everything.

I solved this during a morning hike using Claude Code sub-agents — and it worked perfectly on the first try.

## What Are Claude Code Sub-Agents?

Claude Code sub-agents are AI specialists defined in simple markdown files. Unlike CrewAI or AutoGen, which require Python programming, Claude Code uses natural language instructions. You describe what you want in English, not code.

Each agent lives in `.claude/agents/`

as a markdown file with:

- A specific role and responsibility
- Access to tools (file operations, command execution)
- Natural language instructions for its task

Think of it as hiring a team of specialists who never sleep and always follow instructions perfectly.

## The Seven-Agent Orchestra

Here’s the team that transformed my documentation workflow:

## 1. Workflow Orchestrator — The Project Manager

Coordinates all other agents, manages state, handles errors, and ensures smooth operations. Never does the actual work. It just orchestrates. This is actually a key concept when creating agents. This is like the manager agent that manages the other employee agents and makes sure they get their work done, minus the TPS reports.

## 2. Mermaid Extractor — The Detective

Scans markdown files, finds every Mermaid diagram, and extracts them to separate `.mmd`

files with intelligent naming.

## 3. Image Generator — The Artist

Converts Mermaid code to PNG images using the Mermaid CLI with optimized parameters for each diagram type.

## 4. Markdown Rebuilder — The Editor

Creates new markdown files where Mermaid code blocks are replaced with image links, preserving all other content.

## 5. Pandoc Converter — The Publisher

Generates professional PDFs and Word documents, monitors for errors, and signals when help is needed.

## 6. UTF Sanitizer — The Problem Solver

Activates only when UTF-8 errors occur, intelligently replaces problematic characters with ASCII equivalents.

## 7. File Organizer — The Office Manager

Creates directory structures, moves files to proper locations, handles cleanup, and maintains order.

To see the full markdown for each agent, check out this [more detailed version of the project](/@richardhightower/claude-code-sub-agents-agentic-programming-for-the-masses-5f6aed085333). The longer explanation goes into depth, explaining each sub-agent and providing a lot more background, as well as the actual “code” listings for each agent. The code is just natural language.

## The Magic Command

Here’s what triggered everything:

**Me**: “Generate mermaid diagrams, word docs, pdf docs, everything … go”

**Claude Code**: *Orchestrates the entire pipeline automatically*

## Real Results

From my actual implementation:

**4 Markdown files**processed**8 Mermaid diagrams**extracted and converted**8 PNG images**generated**5 PDF documents**created**4 Word documents**produced**27 UTF-8 errors**automatically resolved**100% success rate**on first attempt**Zero lines of code**written

Total time: ~15 minutes. Human intervention: Zero.

## Why This Changes Everything

## Natural Language Replaces Programming

The traditional approach requires expertise in Python, mastery of regular expressions (regex), error handling patterns, and knowledge of encoding. Claude Code requires the ability to describe what you want in English. That’s it.

## Intelligent Error Recovery

When Pandoc hit UTF-8 errors, the system didn’t crash. The orchestrator recognized the issue, activated the UTF sanitizer, and retried automatically. This adaptive behavior would require extensive programming in traditional systems.

## Self-Documenting System

The agent files ARE the documentation. When someone asks how PDF generation works, show them the pandoc-converter agent. It’s readable by anyone who understands English.

## Build Your Own in 10 Minutes

## Step 1: Install Prerequisites

`npm install -g @mermaid-js/mermaid-cli`

brew install pandoc

## Step 2: Create Structure

`mkdir -p .claude/agents`

mkdir -p docs/{markdown,pdf,word}

## Step 3: Define Your Agents

Create markdown files in `.claude/agents/`

with clear instructions for each specialist.

## Step 4: Run It

Tell Claude Code: “Use the workflow-orchestrator to process all markdown files.”

Watch the magic happen.

## The Paradigm Shift

We’re moving from “code that calls AI” to “AI that occasionally executes code.” This democratizes automation — business analysts, writers, and researchers can build sophisticated pipelines without programming knowledge.

The orchestrator pattern is key. Having one agent coordinate others transformed inconsistent results into reliable automation. Each agent has one job, making the system maintainable and extensible.

## The Bottom Line

I replaced days’ up to a week's’ worth of traditional development with minutes of agent configuration, which is a natural language description of what each sub-agent should do. The system is more maintainable, adaptable, and accessible than any code I could have written.

Most remarkably? It worked perfectly on the first attempt. No debugging. No Stack Overflow. Just natural language transforming into a production-ready system.

The future of automation isn’t about writing better code — it’s about orchestrating intelligent agents. And that future is available today with Claude Code.

*Want the full implementation details, all seven agent definitions, and deeper insights? Check out my **complete 28-minute article on Medium**.*

*Ready to build your own agent orchestration? What repetitive task will you automate first?*

#ClaudeCode #NoCode #AIAgents #Automation #DocumentProcessing

## About the Author

Hey there! I’m Rick Hightower, and I’ve had the pleasure of working as an executive and data engineer at a Fortune 100 fintech company. During my time there, I had the opportunity to work on some exciting Machine Learning and AI solutions that helped create better customer experiences. I love both the theory behind AI and finding practical ways to apply it in real-world situations.

I’ve picked up some certifications along the way (TensorFlow-certified and completed Stanford’s Machine Learning Specialization), which have been super helpful in my journey. I enjoy combining classroom knowledge with hands-on experience. Throughout my career, I’ve worked with supervised learning, neural networks, and other exciting AI concepts, applying them to real-world enterprise solutions that make a meaningful difference.

Follow Rick on [LinkedIn](https://www.linkedin.com/in/rickhigh/) or [Medium](/@richardhightower) for more enterprise AI insights.