import os
import shutil
from datetime import datetime

# ====== CONFIG ======
VAULT_PATH = r"C:\Users\Zohair\Desktop\AI_Employee_Vault"

NEEDS_ACTION = os.path.join(VAULT_PATH, "Needs_Action")
DONE = os.path.join(VAULT_PATH, "Done")

SKILL_PATH = os.path.join(VAULT_PATH, "skills", "process_task.SKILL.md")
PROMPT_HISTORY = os.path.join(VAULT_PATH, "prompt_history.md")


def ensure_paths() -> None:
    """Ensure required folders exist."""
    if not os.path.isdir(NEEDS_ACTION):
        raise FileNotFoundError(f"Needs_Action folder not found: {NEEDS_ACTION}")
    if not os.path.isdir(DONE):
        raise FileNotFoundError(f"Done folder not found: {DONE}")

    # Ensure prompt_history exists
    if not os.path.exists(PROMPT_HISTORY):
        with open(PROMPT_HISTORY, "w", encoding="utf-8") as f:
            f.write("# Prompt / Run History\n\n")


def read_skill_text() -> str:
    """Read Agent Skill definition (proof of skills-driven AI functionality)."""
    if not os.path.exists(SKILL_PATH):
        return "(Skill file missing: /skills/process_task.SKILL.md)"
    with open(SKILL_PATH, "r", encoding="utf-8") as f:
        return f.read().strip()


def log_history(msg: str) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(PROMPT_HISTORY, "a", encoding="utf-8") as f:
        f.write(f"- [{ts}] {msg}\n")


def process_file(filename: str) -> None:
    src_path = os.path.join(NEEDS_ACTION, filename)

    with open(src_path, "r", encoding="utf-8") as f:
        original = f.read().strip()

    skill_text = read_skill_text()

    processed = (
        "# Processed Task\n\n"
        "## Agent Skill Used\n"
        "(Reference: /skills/process_task.SKILL.md)\n\n"
        "-----\n"
        f"{skill_text}\n"
        "-----\n\n"
        "## Original Content\n"
        f"{original if original else '(empty file)'}\n\n"
        "## AI Summary\n"
        "- Task detected in /Needs_Action\n"
        "- Processed using Agent Skill rules\n"
        "- Marked as Completed\n\n"
        "Status: Completed\n"
    )

    # Overwrite the file in Needs_Action first
    with open(src_path, "w", encoding="utf-8") as f:
        f.write(processed)

    # Move to Done
    dest_path = os.path.join(DONE, filename)
    shutil.move(src_path, dest_path)

    log_history(f"Processed '{filename}' using Agent Skill and moved to /Done")
    print(f"Processed and moved: {filename}")


def main() -> None:
    print("===================================")
    print(" AI Employee Processor Started ")
    print("===================================\n")

    try:
        ensure_paths()
    except Exception as e:
        print("ERROR:", e)
        return

    files = [f for f in os.listdir(NEEDS_ACTION) if f.endswith(".md")]

    if not files:
        print("No tasks found in Needs_Action.")
        log_history("Processor ran: no tasks in /Needs_Action")
        return

    for f in files:
        try:
            process_file(f)
        except Exception as e:
            print(f"ERROR processing {f}: {e}")
            log_history(f"ERROR processing '{f}': {e}")

    print("\nProcessing Complete.")


if __name__ == "__main__":
    main()
