"""Tools primitive — tool system with ABC interface and built-in tools."""

from __future__ import annotations

from aizen.tools._stubs import BaseTool, ToolExecutor, ToolSpec

# Import built-in tools to trigger @ToolRegistry.register() decorators.
# Each is wrapped in try/except so the package loads even before the
# individual tool modules are created.
try:
    import aizen.tools.calculator  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.think  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.retrieval  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.llm_tool  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.file_read  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.web_search  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.code_interpreter  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.code_interpreter_docker  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.repl  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.storage_tools  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.mcp_adapter  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.channel_tools  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.http_request  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.docker_shell_exec  # noqa: F401
    import aizen.tools.shell_exec  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.memory_manage  # noqa: F401
except ImportError:
    pass
try:
    import aizen.tools.user_profile_manage  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.skill_manage  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.file_write  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.apply_patch  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.git_tool  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.db_query  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.pdf_tool  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.image_tool  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.audio_tool  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.knowledge_tools  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.text_to_speech  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.digest_collect  # noqa: F401
except ImportError:
    pass

__all__ = ["BaseTool", "ToolExecutor", "ToolSpec"]
