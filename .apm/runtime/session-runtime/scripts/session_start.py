"""Announce a project-owned ECC handoff without reading its contents."""

import json
from pathlib import Path
import sys


def handoff_root(event):
    if not isinstance(event, dict):
        return None
    event_name = event.get("hook_event_name")
    copilot_session = (
        event_name is None
        and isinstance(event.get("sessionId"), str)
        and event.get("source") in ("startup", "resume", "new")
    )
    roots_key = workspace_roots_key(event)
    if roots_key:
        roots = event.get(roots_key)
        if not isinstance(roots, list) or len(roots) != 1:
            return None
        cwd = roots[0]
    elif event_name == "SessionStart" or copilot_session:
        cwd = event.get("cwd")
    else:
        return None
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        return None
    try:
        directory = Path(cwd).resolve(strict=True)
        if not directory.is_dir():
            return None
        for parent in (directory, *directory.parents):
            if (parent / ".git").exists():
                handoff_dir = parent / ".ecc"
                note = handoff_dir / "session.md"
                if not handoff_dir.is_symlink() and not note.is_symlink() and note.is_file():
                    return parent
                return None
    except (OSError, RuntimeError, ValueError):
        return None
    return None


def workspace_roots_key(event):
    if event.get("hook_event_name") == "sessionStart":
        return "workspace_roots"
    if isinstance(event.get("conversationId"), str) and "workspacePaths" in event:
        return "workspacePaths"
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except (ValueError, OSError):
        return
    root = handoff_root(event)
    if root is not None:
        context = (
            "This Git project has an ECC handoff at .ecc/session.md relative "
            "to its root. Consult it only when resuming related work, and "
            "verify any recorded state against the current project."
        )
        roots_key = workspace_roots_key(event)
        if roots_key == "workspace_roots":
            output = {"additional_context": context}
        elif roots_key == "workspacePaths":
            output = {"injectSteps": [{"systemMessage": {"systemMessage": context}}]}
        elif "sessionId" in event:
            output = {"additionalContext": context}
        else:
            output = {"hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": context,
            }}
        print(json.dumps(output))


if __name__ == "__main__":
    main()
