from __future__ import annotations

import io

from overmind.runners.protocols import ONE_SHOT
from overmind.sessions.terminal_session import TerminalSession
from overmind.sessions.transcript_store import TranscriptStore


class _DummyProcess:
    def __init__(self) -> None:
        self.stdin = io.StringIO()
        self.stdout = io.StringIO("")

    def poll(self):
        return None

    def terminate(self) -> None:
        return None

    def wait(self, timeout=None) -> None:
        return None


def test_terminal_session_starts_with_shell_false(tmp_path, monkeypatch):
    captured: dict[str, object] = {}

    def fake_popen(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return _DummyProcess()

    monkeypatch.setattr("subprocess.Popen", fake_popen)

    session = TerminalSession(
        session_id="sess-1",
        runner_id="codex_main",
        task_id="task-1",
        command="codex exec -",
        cwd=tmp_path,
        transcript_store=TranscriptStore(tmp_path / "transcripts"),
        protocol=ONE_SHOT,
    )

    session.start("PROJECT:\nHello\n")

    assert captured["kwargs"]["shell"] is False
