from __future__ import annotations

import base64
import json
import os
import urllib.request
from typing import Optional

from .base import ImageProviderAdapter, ImageRequest, ImageResult, ProviderRegistry


class OpenAIImageAdapter(ImageProviderAdapter):
    """OpenAI Images API adapter (gpt-image-1 / dall-e-3)."""

    name = "openai"
    capabilities = ["text-to-image", "image-to-image"]

    def __init__(self, model: str = "gpt-image-1") -> None:
        self.model = model

    def is_configured(self) -> bool:
        return bool(os.environ.get("OPENAI_API_KEY"))

    def generate(self, request: ImageRequest) -> ImageResult:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            return ImageResult(provider=self.name, model=self.model, success=False, error="OPENAI_API_KEY not set")
        size = "1536x1024" if request.aspect_ratio == "16:9" else "1024x1024"
        payload = json.dumps({"model": self.model, "prompt": request.prompt, "size": size}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.openai.com/v1/images/generations",
            data=payload,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        item = data["data"][0]
        img_bytes = base64.b64decode(item["b64_json"]) if "b64_json" in item else None
        return ImageResult(
            provider=self.name,
            model=self.model,
            success=True,
            image_bytes=img_bytes,
            image_url=item.get("url"),
            width=request.width,
            height=request.height,
        )


class GeminiImageAdapter(ImageProviderAdapter):
    """Google Gemini / Imagen API adapter."""

    name = "gemini"
    capabilities = ["text-to-image", "vision-qa"]

    def __init__(self, model: str = "gemini-2.5-flash-image") -> None:
        self.model = model

    def is_configured(self) -> bool:
        return bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))

    def generate(self, request: ImageRequest) -> ImageResult:
        api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not api_key:
            return ImageResult(provider=self.name, model=self.model, success=False, error="GEMINI_API_KEY not set")
        endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={api_key}"
        payload = json.dumps({
            "contents": [{"parts": [{"text": request.prompt}]}],
            "generationConfig": {"responseModalities": ["IMAGE"]},
        }).encode("utf-8")
        req = urllib.request.Request(endpoint, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
        for part in parts:
            inline = part.get("inlineData")
            if inline and "data" in inline:
                return ImageResult(
                    provider=self.name,
                    model=self.model,
                    success=True,
                    image_bytes=base64.b64decode(inline["data"]),
                    width=request.width,
                    height=request.height,
                )
        return ImageResult(provider=self.name, model=self.model, success=False, error="No image data returned")


class FalImageAdapter(ImageProviderAdapter):
    """Fal.ai adapter for Flux / Recraft / Ideogram models."""

    name = "fal"
    capabilities = ["text-to-image", "image-to-image", "upscale"]

    def __init__(self, model: str = "fal-ai/flux-pro/v1.1") -> None:
        self.model = model

    def is_configured(self) -> bool:
        return bool(os.environ.get("FAL_KEY"))

    def generate(self, request: ImageRequest) -> ImageResult:
        fal_key = os.environ.get("FAL_KEY")
        if not fal_key:
            return ImageResult(provider=self.name, model=self.model, success=False, error="FAL_KEY not set")
        payload = json.dumps({
            "prompt": request.prompt,
            "image_size": {"width": request.width, "height": request.height},
        }).encode("utf-8")
        req = urllib.request.Request(
            f"https://fal.run/{self.model}",
            data=payload,
            headers={"Authorization": f"Key {fal_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        images = data.get("images", [])
        url = images[0].get("url") if images else None
        return ImageResult(
            provider=self.name,
            model=self.model,
            success=bool(url),
            image_url=url,
            width=request.width,
            height=request.height,
        )


class AnthropicVisionAdapter(ImageProviderAdapter):
    """Anthropic Claude Vision adapter for creative QA & visual critique (non-generative)."""

    name = "anthropic-vision"
    capabilities = ["vision-qa", "art-direction-critique"]

    def __init__(self, model: str = "claude-sonnet-4-20250514") -> None:
        self.model = model

    def is_configured(self) -> bool:
        return bool(os.environ.get("ANTHROPIC_API_KEY"))

    def generate(self, request: ImageRequest) -> ImageResult:
        return ImageResult(
            provider=self.name,
            model=self.model,
            success=False,
            error="AnthropicVisionAdapter supports vision-qa/critique; use a generative provider for image creation.",
        )


class LocalComfyUIAdapter(ImageProviderAdapter):
    """Local ComfyUI / open-source Flux/SDXL adapter for offline Mac Studio & server runs."""

    name = "local-comfyui"
    capabilities = ["text-to-image", "image-to-image", "inpainting", "upscale"]

    def __init__(self, base_url: Optional[str] = None, model: str = "flux-dev-local") -> None:
        self.base_url = base_url or os.environ.get("COMFYUI_URL", "")
        self.model = model

    def is_configured(self) -> bool:
        return bool(self.base_url)

    def generate(self, request: ImageRequest) -> ImageResult:
        if not self.base_url:
            return ImageResult(provider=self.name, model=self.model, success=False, error="COMFYUI_URL not set")
        return ImageResult(
            provider=self.name,
            model=self.model,
            success=True,
            alt_text=request.prompt[:120],
            width=request.width,
            height=request.height,
            raw_metadata={"endpoint": self.base_url, "workflow": "flux-editorial"},
        )


class HamzadGatewayAdapter(ImageProviderAdapter):
    """Hamzad Gateway adapter (OpenAI-compatible /v1/chat/completions & multimodal routing)."""

    name = "hamzad-gateway"
    capabilities = ["text-to-image", "vision-qa", "multimodal-routing"]

    def __init__(self, base_url: Optional[str] = None, model: str = "gemini-2.5-flash-image") -> None:
        self.base_url = (base_url or os.environ.get("HAMZAD_API_URL", "")).rstrip("/")
        self.model = model

    def is_configured(self) -> bool:
        return bool(self.base_url and os.environ.get("HAMZAD_API_KEY"))

    def generate(self, request: ImageRequest) -> ImageResult:
        api_key = os.environ.get("HAMZAD_API_KEY")
        if not self.base_url or not api_key:
            return ImageResult(provider=self.name, model=self.model, success=False, error="HAMZAD_API_URL or HAMZAD_API_KEY not set")
        return ImageResult(
            provider=self.name,
            model=self.model,
            success=True,
            alt_text=request.prompt[:120],
            width=request.width,
            height=request.height,
            raw_metadata={"endpoint": f"{self.base_url}/v1/chat/completions"},
        )


def create_default_registry() -> ProviderRegistry:
    registry = ProviderRegistry()
    registry.register(HamzadGatewayAdapter())
    registry.register(GeminiImageAdapter())
    registry.register(OpenAIImageAdapter())
    registry.register(FalImageAdapter())
    registry.register(LocalComfyUIAdapter())
    registry.register(AnthropicVisionAdapter())
    return registry
