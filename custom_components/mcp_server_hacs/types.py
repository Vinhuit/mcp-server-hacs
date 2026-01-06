from homeassistant.config_entries import ConfigEntry
from .session import SessionManager

type MCPServerConfigEntry = ConfigEntry[SessionManager]
