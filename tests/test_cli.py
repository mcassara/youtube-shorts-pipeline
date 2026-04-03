"""CLI compatibility tests for topic/news flags."""

import sys
from pathlib import Path
from unittest.mock import patch

from verticals.__main__ import main


class TestCLITopicAlias:
    @patch.object(Path, "exists", return_value=True)
    @patch("verticals.__main__.cmd_run")
    def test_run_accepts_topic_alias(self, mock_cmd_run, _mock_path_exists):
        with patch.object(sys, "argv", ["verticals", "run", "--topic", "AI headline", "--dry-run"]):
            main()

        args = mock_cmd_run.call_args[0][0]
        assert args.news == "AI headline"
        assert args.topic == "AI headline"

    @patch.object(Path, "exists", return_value=True)
    @patch("verticals.__main__.cmd_draft")
    def test_draft_accepts_topic_alias(self, mock_cmd_draft, _mock_path_exists):
        with patch.object(sys, "argv", ["verticals", "draft", "--topic", "Finance story"]):
            main()

        args = mock_cmd_draft.call_args[0][0]
        assert args.news == "Finance story"
        assert args.topic == "Finance story"

    @patch.object(Path, "exists", return_value=True)
    @patch("verticals.__main__.cmd_run")
    def test_affordable_preset_sets_gemini_and_edge(self, mock_cmd_run, _mock_path_exists):
        with patch.object(sys, "argv", ["verticals", "run", "--topic", "AI headline", "--preset", "affordable", "--dry-run"]):
            main()

        args = mock_cmd_run.call_args[0][0]
        assert args.provider == "gemini"
        assert args.voice == "edge"

    @patch.object(Path, "exists", return_value=True)
    @patch("verticals.__main__.cmd_run")
    def test_affordable_preset_respects_explicit_overrides(self, mock_cmd_run, _mock_path_exists):
        with patch.object(sys, "argv", ["verticals", "run", "--topic", "AI headline", "--preset", "affordable", "--provider", "openai", "--voice", "elevenlabs", "--dry-run"]):
            main()

        args = mock_cmd_run.call_args[0][0]
        assert args.provider == "openai"
        assert args.voice == "elevenlabs"

    @patch.object(Path, "exists", return_value=True)
    def test_run_requires_topic_or_discover(self, _mock_path_exists, capsys):
        with patch.object(sys, "argv", ["verticals", "run"]):
            try:
                main()
            except SystemExit as exc:
                assert exc.code == 1

        captured = capsys.readouterr()
        assert "--topic/--news or --discover required" in captured.out
