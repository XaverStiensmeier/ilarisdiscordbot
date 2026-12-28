from types import SimpleNamespace

import discord
import discord.ext.commands as commands
from discord.ext.commands import Cog, command
import pytest
import pytest_asyncio
import discord.ext.test as dpytest
# from messages import msg

# bot fixture is defined in conftest.py and automatically provided by pytest


@pytest.mark.asyncio
@pytest.mark.parametrize("name", ["glist", "gcreate", "gbeitreten", "gpurge"])
async def test_group_commands_require_a_guild(bot, name):
    command = bot.get_command(name)
    ctx = SimpleNamespace(bot=bot, command=command, guild=None)
    with pytest.raises(commands.NoPrivateMessage):
        await command.can_run(ctx)


@pytest.mark.asyncio
async def test_helloilaris(bot):
    await dpytest.message("!glist")
    assert dpytest.verify().message()