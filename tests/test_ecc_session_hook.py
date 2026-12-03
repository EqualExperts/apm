import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


HOOK = (
    Path(__file__).resolve().parents[1]
    / ".apm/runtime/ecc-session-runtime/scripts/session_start.py"
)
HOOK_CONFIG = HOOK.parent.parent / ".apm/hooks/session-start.json"


class SessionStartHookTests(unittest.TestCase):
    def invoke(self, payload):
        return subprocess.run(
            [sys.executable, str(HOOK)], input=payload,
            text=True, capture_output=True, check=True,
        ).stdout

    def event(self, directory, name="SessionStart"):
        return json.dumps({"hook_event_name": name, "cwd": str(directory)})

    def test_announces_project_note_from_nested_worktree_path(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").write_text("gitdir: elsewhere", encoding="utf-8")
            (root / ".ecc").mkdir()
            (root / "nested").mkdir()
            note = root / ".ecc/session.md"
            note.write_text("Synthetic private fixture", encoding="utf-8")
            output = self.invoke(self.event(root / "nested"))
            context = json.loads(output)["hookSpecificOutput"]
            self.assertEqual(context["hookEventName"], "SessionStart")
            self.assertIn(".ecc/session.md", context["additionalContext"])
            self.assertNotIn("Synthetic private fixture", output)

    def test_ignores_invalid_events_missing_notes_and_nested_repositories(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            self.assertEqual(self.invoke("{"), "")
            self.assertEqual(self.invoke(self.event(root, "Stop")), "")
            self.assertEqual(self.invoke(self.event(root)), "")
            (root / ".ecc").mkdir()
            (root / ".ecc/session.md").touch()
            (root / "nested/.git").mkdir(parents=True)
            self.assertEqual(self.invoke(self.event(root / "nested")), "")

    def test_emits_copilot_context_for_camel_case_payload(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            (root / ".ecc").mkdir()
            (root / ".ecc/session.md").touch()
            output = self.invoke(json.dumps({
                "cwd": str(root), "sessionId": "fixture", "source": "startup",
            }))
            self.assertIn(".ecc/session.md", json.loads(output)["additionalContext"])

    def test_emits_cursor_context_for_one_workspace_root(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            (root / ".ecc").mkdir()
            (root / ".ecc/session.md").touch()
            event = {"hook_event_name": "sessionStart", "workspace_roots": [str(root)]}
            self.assertIn(
                ".ecc/session.md",
                json.loads(self.invoke(json.dumps(event)))["additional_context"],
            )
            event["workspace_roots"].append(str(root / "another-project"))
            self.assertEqual(self.invoke(json.dumps(event)), "")

    def test_emits_antigravity_system_message(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            (root / ".ecc").mkdir()
            (root / ".ecc/session.md").touch()
            output = self.invoke(json.dumps({
                "conversationId": "fixture", "workspacePaths": [str(root)],
            }))
            message = json.loads(output)["injectSteps"][0]["systemMessage"]
            self.assertIn(".ecc/session.md", message["systemMessage"])

    def test_antigravity_command_runs_from_config_directory(self):
        with TemporaryDirectory(prefix="ecc test ") as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            (root / ".ecc").mkdir()
            (root / ".ecc/session.md").touch()
            package = Path(".agents/hooks/ecc-session-runtime")
            deployed = root / package / "scripts/session_start.py"
            deployed.parent.mkdir(parents=True)
            shutil.copyfile(HOOK, deployed)
            config = json.loads(HOOK_CONFIG.read_text(encoding="utf-8"))
            command = config["hooks"]["SessionStart"][0]["hooks"][0]["command"]
            executable, *arguments = shlex.split(
                command.replace("${PLUGIN_ROOT}", package.as_posix())
            )
            self.assertEqual(executable, "python3")
            event = {"conversationId": "fixture", "workspacePaths": [str(root)]}
            for cwd in (root, root / ".agents"):
                with self.subTest(cwd=cwd):
                    result = subprocess.run(
                        [sys.executable, *arguments], cwd=cwd, input=json.dumps(event),
                        text=True, capture_output=True, check=True,
                    )
                    message = json.loads(result.stdout)["injectSteps"][0]["systemMessage"]
                    self.assertIn(".ecc/session.md", message["systemMessage"])

    def test_ignores_symlinked_note_directory(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".git").mkdir()
            (root / "shared").mkdir()
            (root / "shared/session.md").touch()
            (root / ".ecc").symlink_to(root / "shared", target_is_directory=True)
            self.assertEqual(self.invoke(self.event(root)), "")
