import importlib.metadata
from pathlib import Path
from unittest.mock import patch

import pytest
from errbot import ValidationException
from errbot.backends.base import Message
from errbot.utils import entry_point_plugins, find_roots

pytest_plugins = ["errbot.backends.test"]


class TestPackaging:
    def test_entry_point_registered(self):
        eps = importlib.metadata.entry_points(group="errbot.plugins")
        names = [ep.name for ep in eps]
        assert "skeleton" in names

        ep = next(ep for ep in eps if ep.name == "skeleton")
        plugin_cls = ep.load()
        assert plugin_cls.__name__ == "Skeleton"

    def test_entry_point_discovers_plug_file(self):
        paths = entry_point_plugins("errbot.plugins")
        plug_files = [Path(p) / "skeleton.plug" for p in paths if (Path(p) / "skeleton.plug").exists()]
        assert plug_files, "Expected skeleton.plug to be discoverable via errbot.plugins entry point"

    def test_repo_root_discovers_plug_file(self):
        repo_root = Path(__file__).resolve().parent.parent
        roots = find_roots(str(repo_root))
        expected = str(repo_root / "src" / "skeleton")
        assert expected in roots


class TestSkeletonPlugin:
    def test_plugin_loads_and_shows_in_status(self, testbot):
        testbot.push_message("!status plugins")
        assert "Skeleton" in testbot.pop_message()
        assert testbot.bot.plugin_manager.plugins["Skeleton"].is_activated is True

    @pytest.mark.parametrize("cmd", ["!example", "!example one two"])
    def test_example_command(self, testbot, cmd):
        testbot.push_message(cmd)
        assert testbot.pop_message() == "Example"

    def test_hello_command(self, testbot):
        testbot.push_message("!hello Alice")
        assert testbot.pop_message() == "Hello Alice."

    @pytest.mark.parametrize("number", [42, 0])
    def test_hello_command_with_favorite_number(self, testbot, number):
        testbot.push_message(f"!hello Alice --favorite-number {number}")
        assert testbot.pop_message() == f"Hello Alice, I hear your favorite number is {number}."

    def test_example_webhook(self, testbot):
        plugin = testbot.bot.plugin_manager.plugins["Skeleton"]
        assert getattr(plugin.example_webhook, "_err_webhook_uri_rule", None) == "/example_webhook"
        assert plugin.example_webhook({"key": "value"}) == "Example"

    def test_configuration_template_and_validation(self, testbot):
        plugin = testbot.bot.plugin_manager.plugins["Skeleton"]
        assert plugin.get_configuration_template() == {
            "EXAMPLE_KEY_1": "Example value",
            "EXAMPLE_KEY_2": ["Example", "Value"],
        }

        plugin.check_configuration({"EXAMPLE_KEY_1": "custom", "EXAMPLE_KEY_2": ["a", "b"]})

        with pytest.raises(ValidationException):
            plugin.check_configuration({"EXAMPLE_KEY_1": 123, "EXAMPLE_KEY_2": ["a"]})

        testbot.push_message("!plugin config Skeleton {'EXAMPLE_KEY_1': 'custom', 'EXAMPLE_KEY_2': ['a', 'b']}")
        assert "Plugin configuration done." in testbot.pop_message()

    def test_lifecycle_and_callbacks(self, testbot):
        plugin = testbot.bot.plugin_manager.plugins["Skeleton"]
        msg = Message(body="hello")

        assert plugin.callback_connect() is None
        assert plugin.callback_message(msg) is None
        assert plugin.callback_botmessage(msg) is None

        with (
            patch.object(plugin, "callback_message", wraps=plugin.callback_message) as mock_cb_msg,
            patch.object(plugin, "callback_botmessage", wraps=plugin.callback_botmessage) as mock_cb_botmsg,
        ):
            testbot.push_message("!example")
            assert testbot.pop_message() == "Example"
            mock_cb_msg.assert_called()
            mock_cb_botmsg.assert_called()

        testbot.push_message("!plugin deactivate Skeleton")
        assert "deactivated" in testbot.pop_message()
        assert plugin.is_activated is False

        testbot.push_message("!plugin activate Skeleton")
        assert "activated" in testbot.pop_message()
        assert plugin.is_activated is True
