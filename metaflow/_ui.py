"""
Metaflow UI configuration module.

Provides environment-specific UI customization for branding different environments
(dev, staging, prod). Configuration options can be set via environment variables
with the METAFLOW_UI_ prefix.
"""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class UIConfig:
    """Configuration for Metaflow UI appearance."""

    header_color: Optional[str] = None
    header_text: Optional[str] = None
    logo_url: Optional[str] = None
    favicon_url: Optional[str] = None
    custom_css: Optional[str] = None

    @classmethod
    def from_environment(cls) -> "UIConfig":
        """Create UIConfig from environment variables."""
        return cls(
            header_color=os.environ.get("METAFLOW_UI_HEADER_COLOR"),
            header_text=os.environ.get("METAFLOW_UI_HEADER_TEXT"),
            logo_url=os.environ.get("METAFLOW_UI_LOGO_URL"),
            favicon_url=os.environ.get("METAFLOW_UI_FAVICON_URL"),
            custom_css=os.environ.get("METAFLOW_UI_CUSTOM_CSS"),
        )

    def to_dict(self) -> dict:
        """Convert config to dictionary, excluding None values."""
        return {k: v for k, v in self.__dict__.items() if v is not None}


def get_ui_config() -> UIConfig:
    """Get current UI configuration from environment."""
    return UIConfig.from_environment()
