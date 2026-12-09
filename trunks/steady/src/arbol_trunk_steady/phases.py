"""Prepare accepted Exchange data and hand it to the next phase."""

from collections.abc import Awaitable, Callable
from pathlib import Path

from . import chat_title
from .end import End
from .phase_details import PhaseDetails


async def intake(home: Path, details: PhaseDetails, execute: Callable[[], Awaitable[End]],
                 *, needs_title: bool = False) -> End:
    details.enter("intake")
    if needs_title:
        chat_title.launch(home, details)
    return await planning(details, execute)


async def planning(details: PhaseDetails, execute: Callable[[], Awaitable[End]]) -> End:
    """Continue to Execution."""
    details.enter("planning")
    return await execute()


def finalization(details: PhaseDetails, outcome: End) -> End:
    """Pass the outcome to the shared Exchange end handling."""
    details.enter("finalization")
    details.finish()
    return outcome
