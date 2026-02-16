# Personal AI Employee – Bronze Tier

## Overview
This project implements a Local-First Autonomous AI Employee using Claude Code and Obsidian.

The system follows a Perception ? Reasoning ? Action workflow:

- Watcher monitors /Inbox
- Files move to /Needs_Action
- Claude processes tasks using Agent Skills
- Processed tasks move to /Done

## Architecture

### 1. Memory Layer
- Obsidian Vault
- Dashboard.md
- Company_Handbook.md

### 2. Perception Layer
- Python File Watcher

### 3. Reasoning Layer
- Claude Code
- process_task.SKILL.md

### 4. Workflow
Inbox ? Needs_Action ? Claude Processing ? Done

## Bronze Tier Features (PDF Compliant)

- Obsidian Vault Setup
- One Working Watcher
- Claude Read/Write Vault
- Agent Skills Implementation
- Structured Task Processing
- Git Version Control

## Security

- Local-first architecture
- No credentials stored in vault
- Manual execution of Claude
- No external auto-actions

## How To Run

1. Drop a .md file inside /Inbox
2. Run: python watcher.py
3. Run Claude and process tasks
4. File moves to /Done

## Status

Bronze Tier Complete
