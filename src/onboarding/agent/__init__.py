"""Agent v1: a bounded, hand-written ReAct loop (Day 14).

No framework — the reason → act → observe cycle is written explicitly so the
failure modes (runaway loops, unbounded cost, silent tool errors) are visible
and guarded: step budget, termination rules, cost guard, and a full decision
log.
"""

from onboarding.agent.models import AgentResult, AgentStep
from onboarding.agent.react import ReActAgent
from onboarding.agent.tools import AgentTools

__all__ = ["AgentResult", "AgentStep", "AgentTools", "ReActAgent"]
