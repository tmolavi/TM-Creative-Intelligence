from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class ImageRequest:
    """Provider-independent creative image request."""

    prompt: str
    aspect_ratio: str = "16:9"
    width: int = 1600
    height: int = 900
    style_preset: str = "editorial-cinematic"
    negative_prompt: str = "blurry, watermark, generic stock portrait, cluttered text"
    reference_image_path: Optional[str] = None
    output_format: str = "webp"
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ImageResult:
    """Normalized response from any image provider adapter."""

    provider: str
    model: str
    success: bool
    image_bytes: Optional[bytes] = None
    image_url: Optional[str] = None
    output_path: Optional[str] = None
    alt_text: str = ""
    width: int = 0
    height: int = 0
    error: Optional[str] = None
    raw_metadata: Dict[str, Any] = field(default_factory=dict)


class ImageProviderAdapter(ABC):
    """Abstract base class for all image generation/editing/vision adapters."""

    name: str = "base"
    capabilities: List[str] = ["text-to-image"]

    @abstractmethod
    def is_configured(self) -> bool:
        """Return True if required runtime credentials or local endpoint exist."""

    @abstractmethod
    def generate(self, request: ImageRequest) -> ImageResult:
        """Generate an image from an ImageRequest."""


class MockImageProvider(ImageProviderAdapter):
    """Deterministic offline mock provider for unit tests and CI."""

    name = "mock"
    capabilities = ["text-to-image", "image-to-image", "vision-qa"]

    def is_configured(self) -> bool:
        return True

    def generate(self, request: ImageRequest) -> ImageResult:
        dummy_webp = b"RIFF\x00\x00\x00\x00WEBPVP8 "
        return ImageResult(
            provider=self.name,
            model="mock-creative-v1",
            success=True,
            image_bytes=dummy_webp,
            alt_text=f"Editorial visual: {request.prompt[:120]}",
            width=request.width,
            height=request.height,
            raw_metadata={"aspect_ratio": request.aspect_ratio, "style": request.style_preset},
        )


class ProviderRegistry:
    """Registry that selects an available provider without vendor lock-in."""

    def __init__(self) -> None:
        self._adapters: Dict[str, ImageProviderAdapter] = {}

    def register(self, adapter: ImageProviderAdapter) -> None:
        self._adapters[adapter.name] = adapter

    def list_providers(self) -> List[str]:
        return list(self._adapters.keys())

    def available_providers(self) -> List[str]:
        return [name for name, adp in self._adapters.items() if adp.is_configured()]

    def select(self, preferred: Optional[str] = None) -> ImageProviderAdapter:
        if preferred and preferred in self._adapters:
            adp = self._adapters[preferred]
            if adp.is_configured():
                return adp
            raise RuntimeError(f"Preferred provider '{preferred}' is not configured.")
        for adp in self._adapters.values():
            if adp.is_configured():
                return adp
        raise RuntimeError("No configured image provider adapter found.")
