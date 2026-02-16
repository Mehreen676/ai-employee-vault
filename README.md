# AI Employee Vault (Bronze Tier) — Hackathon 0

A simple **Personal AI Employee** workflow using an Obsidian vault + local Python automation.

---

## ✅ What this does (Bronze Tier)

- You drop a task note (markdown) into **/Inbox**
- `watcher.py` moves it to **/Needs_Action**
- `processor.py` reads the task, rewrites it into a processed format (adds AI summary + status)
- Then moves the completed file to **/Done**
- Skill documentation lives in **/skills** (Agent Skill format)

---

## 📁 Vault Structure

AI_Employee_Vault/
├── Inbox/
├── Needs_Action/
├── Done/
├── skills/
│ └── process_task.SKILL.md
├── specs/
├── Company_Handbook.md
├── Dashboard.md
├── Welcome.md
├── CLAUDE.md
├── prompt_history.md
├── watcher.py
└── processor.py


---

## ⚙️ Requirements

- Python 3.x
- Obsidian (optional but recommended)

---

## 🚀 How to Run

### 1️⃣ Start the watcher (Inbox → Needs_Action)

```powershell
cd C:\Users\Zohair\Desktop\AI_Employee_Vault
python watcher.py

Now create a new task note inside Inbox
Example: skill_test.md
2️⃣ Process tasks (Needs_Action → Done)

Open another terminal:

cd C:\Users\Zohair\Desktop\AI_Employee_Vault
python processor.py

🧠 Agent Skill (Bronze)

All AI functionality is described as an Agent Skill:

skills/process_task.SKILL.md

✅ Bronze Tier Status

    Obsidian vault created

    Inbox / Needs_Action / Done folders

    Watcher script working

    Processor script working

    Agent Skill documented

    Tasks move through the workflow end-to-end

📌 Notes

This is a Bronze Tier implementation (local workflow).

Future upgrades (Silver / Gold):

    Background daemon

    Multiple skills

    Approval workflows

    Cloud sync

    API integration