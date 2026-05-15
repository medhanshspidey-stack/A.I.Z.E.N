"""Data source connectors for Deep Research."""

from aizen.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from aizen.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import aizen.connectors.obsidian  # noqa: F401

try:
    import aizen.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import aizen.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import aizen.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import aizen.connectors.news_rss  # noqa: F401
except ImportError:
    pass
