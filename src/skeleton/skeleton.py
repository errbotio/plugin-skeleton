import argparse
from collections.abc import Mapping
from typing import Any

from errbot import BotPlugin, arg_botcmd, botcmd, webhook
from errbot.backends.base import Message


class Skeleton(BotPlugin):
    """
    Fill in your plugin description here.
    """

    def activate(self) -> None:
        """
        Triggers on plugin activation.

        You should delete it if you're not using it to override any default behaviour.
        """
        super().activate()

    def deactivate(self) -> None:
        """
        Triggers on plugin deactivation.

        You should delete it if you're not using it to override any default behaviour.
        """
        super().deactivate()

    def get_configuration_template(self) -> Mapping[str, Any]:
        """
        Defines the configuration structure this plugin supports.

        You should delete it if your plugin doesn't use any configuration like this.
        """
        return {
            "EXAMPLE_KEY_1": "Example value",
            "EXAMPLE_KEY_2": ["Example", "Value"],
        }

    def check_configuration(self, configuration: Mapping[str, Any]) -> None:
        """
        Triggers when the configuration is checked, shortly before activation.

        Raise an errbot.ValidationException in case of an error.

        You should delete it if you're not using it to override any default behaviour.
        """
        super().check_configuration(configuration)

    def callback_connect(self) -> None:
        """
        Triggers when bot is connected.

        You should delete it if you're not using it to override any default behaviour.
        """

    def callback_message(self, message: Message) -> None:
        """
        Triggered for every received message that isn't coming from the bot itself.

        You should delete it if you're not using it to override any default behaviour.
        """

    def callback_botmessage(self, message: Message) -> None:
        """
        Triggered for every message that comes from the bot itself.

        You should delete it if you're not using it to override any default behaviour.
        """

    @webhook
    def example_webhook(self, incoming_request: Any) -> str:
        """A webhook which simply returns 'Example'."""
        return "Example"

    # Passing split_args_with=None will cause arguments to be split on any kind
    # of whitespace, just like Python's split() does.
    @botcmd(split_args_with=None)
    def example(self, message: Message, args: list[str]) -> str:
        """A command which simply returns 'Example'."""
        return "Example"

    @arg_botcmd("name", type=str)
    @arg_botcmd("--favorite-number", type=int, unpack_args=False)
    def hello(self, message: Message, args: argparse.Namespace) -> str:
        """
        A command which says hello to someone.

        If you include --favorite-number, it will also tell you their
        favorite number.
        """
        if args.favorite_number is not None:
            return f"Hello {args.name}, I hear your favorite number is {args.favorite_number}."
        return f"Hello {args.name}."
