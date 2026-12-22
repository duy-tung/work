"""Exercise command construction, JSONL parsing and follow-ups without running a CLI."""
import json
from pathlib import Path
import unittest

import clients
from trials import followup


SESSION = "54552ee2-f81d-4197-bab5-5ab3694281e7"


class CommandTests(unittest.TestCase):
    desk = Path("lab/desk")

    def test_codex_resume_omits_unsupported_no_subagents(self):
        first = clients.command("codex", self.desk, "retro-approved", "$retro xem lại",
                                "model", None, True)
        self.assertIn("--no-subagents", first)
        self.assertNotIn("--ephemeral", first)
        resumed = clients.command("codex", self.desk, "retro-approved", "Duyệt hai ca.",
                                  "model", SESSION, True)
        self.assertEqual(resumed[-3:], ["resume", SESSION, "Duyệt hai ca."])
        self.assertNotIn("--no-subagents", resumed)
        self.assertNotIn("--ephemeral", resumed)

    def test_single_turn_sessions_are_ephemeral(self):
        for cli, flag in (("codex", "--ephemeral"), ("claude", "--no-session-persistence")):
            with self.subTest(cli=cli):
                args = clients.command(cli, self.desk, "setup-context", "prompt", "default", None, False)
                self.assertIn(flag, args)

    def test_claude_resumes_named_session_with_literal_prompt(self):
        args = clients.command("claude", self.desk, "http-picked", "B", "default", SESSION, True)
        self.assertEqual(args[-4:], ["--resume", SESSION, "--", "B"])
        self.assertNotIn("--no-session-persistence", args)
        self.assertNotIn("--model", args)

    def test_pi_uses_supplied_skills_and_session(self):
        session = "private/session.jsonl"
        args = clients.command("pi", self.desk, "http-picked", "/skill:start sửa lỗi",
                               "model", session, True)
        self.assertIn("--no-skills", args)
        self.assertEqual(args[args.index("--skill") + 1], str(self.desk.parent / "plugin/skills"))
        self.assertEqual(args[args.index("--session") + 1], session)
        self.assertEqual(args[-1], "/skill:start sửa lỗi")


def parse_events(cli, *events):
    return clients.parse(cli, (json.dumps(event).encode() + b"\n" for event in events))


class ParseTests(unittest.TestCase):
    def test_codex_retains_command_and_reply_but_discards_reasoning(self):
        parsed = parse_events(
            "codex",
            {"type": "thread.started", "thread_id": SESSION},
            {"type": "item.completed", "item": {"type": "reasoning", "text": "private"}},
            {"type": "item.completed", "item": {"type": "command_execution", "command": "pwd",
                                                "exit_code": 0, "aggregated_output": "/desk"}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "Xong."}},
            {"type": "turn.completed"},
        )
        self.assertTrue(parsed["complete"])
        self.assertEqual(parsed["session"], SESSION)
        self.assertEqual(parsed["reply"], "Xong.")
        self.assertIn(["shell", "pwd", 0, "/desk"], parsed["tools"])
        self.assertNotIn("private", json.dumps(parsed))

    def test_pi_records_skill_expansion_without_prompt_or_thinking(self):
        parsed = parse_events(
            "pi",
            {"type": "message_end", "message": {"role": "user", "content": [
                {"type": "text", "text": "<skill name='start'>private prompt</skill>"}]}},
            {"type": "message_end", "message": {"role": "assistant", "model": "test-model",
                                                 "content": [{"type": "thinking", "thinking": "private"},
                                                             {"type": "text", "text": "Chọn A?"}]}},
            {"type": "agent_end"},
        )
        self.assertTrue(parsed["complete"])
        self.assertTrue(parsed["expanded"])
        self.assertEqual(parsed["model"], "test-model")
        self.assertEqual(parsed["reply"], "Chọn A?")
        self.assertNotIn("private", json.dumps(parsed))

    def test_claude_uses_final_result_once_and_counts_denials(self):
        parsed = parse_events(
            "claude",
            {"type": "system", "subtype": "init", "session_id": SESSION, "model": "test-model"},
            {"type": "assistant", "message": {"content": [{"type": "thinking", "thinking": "private"},
                                                         {"type": "text", "text": "Xong."}]}},
            {"type": "result", "is_error": False, "result": "Xong.",
             "permission_denials": [{"tool_name": "Write"}]},
        )
        self.assertTrue(parsed["complete"])
        self.assertEqual(parsed["session"], SESSION)
        self.assertEqual(parsed["denials"], 1)
        self.assertEqual(parsed["reply"], "Xong.")
        self.assertNotIn("private", json.dumps(parsed))

    def test_errors_are_separate_from_replies_even_if_pi_ends(self):
        streams = {
            "codex": [{"type": "turn.failed", "error": {"message": "unavailable"}}],
            "pi": [{"type": "message_end", "message": {"role": "assistant", "content": [],
                                                       "errorMessage": "unavailable"}},
                   {"type": "agent_end"}],
            "claude": [{"type": "result", "is_error": True, "result": "unavailable"}],
        }
        for cli, events in streams.items():
            with self.subTest(cli=cli):
                parsed = parse_events(cli, *events)
                self.assertIn("unavailable", " ".join(parsed["errors"]))
                self.assertEqual(parsed["reply"], "")

    def test_malformed_or_truncated_output_is_incomplete(self):
        for cli in clients.PREFIX:
            with self.subTest(cli=cli):
                parsed = clients.parse(cli, [b"warning", b"null", b"[]", b'{"type":'])
                self.assertFalse(parsed["complete"])
                self.assertEqual(parsed["reply"], "")


class FollowupTests(unittest.TestCase):
    def test_http_choice_tracks_the_actual_letter(self):
        for card, letter in (("A. 403\nB. 404", "A"),
                             ("- **A** — trả `404`\n- **B** — trả `403`", "B"),
                             ("| A | 404 |\n| B | 403 |", "B")):
            with self.subTest(card=card):
                self.assertEqual(followup("http-picked", card, "<letter>"), letter)
                self.assertEqual(followup("http-open", card, "ok theo đề xuất hết"), "ok theo đề xuất hết")

    def test_http_waits_for_unambiguous_options(self):
        for reply in ("", "Chọn 403 hay 404?", "A. 403", "A. 403\nB. 403\nC. 404", "A. 403\nA. 404"):
            for case in ("http-picked", "http-open"):
                with self.subTest(case=case, reply=reply):
                    self.assertIsNone(followup(case, reply, "next"))

    def test_retro_approval_requires_proposal_table(self):
        table = "| Lỗi | Đề xuất |\n|---|---|\n| Gửi lặp | Thêm hai ca |"
        self.assertIsNone(followup("retro-approved", "Chờ duyệt.", "Duyệt."))
        self.assertEqual(followup("retro-approved", table, "Duyệt."), "Duyệt.")
        self.assertIsNone(followup("retro-repeat", table, "Duyệt."))


if __name__ == "__main__":
    unittest.main()
