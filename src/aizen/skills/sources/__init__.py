"""Skill source resolvers — Hermes, OpenClaw, generic GitHub."""

from aizen.skills.sources.base import ResolvedSkill, SourceResolver
from aizen.skills.sources.github import GitHubResolver
from aizen.skills.sources.hermes import HERMES_REPO_URL, HermesResolver
from aizen.skills.sources.openclaw import OPENCLAW_REPO_URL, OpenClawResolver

__all__ = [
    "GitHubResolver",
    "HERMES_REPO_URL",
    "HermesResolver",
    "OPENCLAW_REPO_URL",
    "OpenClawResolver",
    "ResolvedSkill",
    "SourceResolver",
]
