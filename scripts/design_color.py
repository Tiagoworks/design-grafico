"""Funções matemáticas de cor, luminância, contraste WCAG 2.1 e APCA Lc."""
from __future__ import annotations
import re
from typing import Tuple

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")

def parse_hex(color: str) -> Tuple[int, int, int]:
    if not isinstance(color, str):
        raise ValueError(f"Cor hex inválida: '{color}'. Use #RGB ou #RRGGBB.")
    match = HEX_RE.fullmatch(color.strip())
    if not match:
        raise ValueError(f"Cor hex inválida: '{color}'. Use #RGB ou #RRGGBB.")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def srgb_channel_to_linear(channel: int) -> float:
    c = channel / 255.0
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: Tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (
        0.2126 * srgb_channel_to_linear(r)
        + 0.7152 * srgb_channel_to_linear(g)
        + 0.0722 * srgb_channel_to_linear(b)
    )


def contrast_ratio(fg_hex: str, bg_hex: str) -> Tuple[float, Tuple[int, int, int], Tuple[int, int, int], float, float]:
    fg_rgb = parse_hex(fg_hex)
    bg_rgb = parse_hex(bg_hex)
    l1 = relative_luminance(fg_rgb)
    l2 = relative_luminance(bg_rgb)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    ratio = (lighter + 0.05) / (darker + 0.05)
    return ratio, fg_rgb, bg_rgb, l1, l2


def apca_luminance(rgb: Tuple[int, int, int]) -> float:
    """Calcula luminância perceptual APCA-W3 0.0.98G-4g sobre sRGB."""
    r, g, b = rgb
    y = (
        0.2126729 * ((r / 255.0) ** 2.4)
        + 0.7151522 * ((g / 255.0) ** 2.4)
        + 0.0721750 * ((b / 255.0) ** 2.4)
    )
    if y < 0.022:
        y += (0.022 - y) ** 1.414
    return y


def apca_contrast_lc(fg_rgb: Tuple[int, int, int], bg_rgb: Tuple[int, int, int]) -> float:
    """Calcula contraste APCA Lc (APCA-W3 0.0.98G-4g) entre texto (fg) e fundo (bg)."""
    y_txt = apca_luminance(fg_rgb)
    y_bg = apca_luminance(bg_rgb)
    if abs(y_bg - y_txt) < 0.0005:
        return 0.0
    if y_bg > y_txt:
        sapc = ((y_bg ** 0.56) - (y_txt ** 0.57)) * 1.14
        output = 0.0 if sapc < 0.1 else sapc - 0.027
    else:
        sapc = ((y_bg ** 0.65) - (y_txt ** 0.62)) * 1.14
        output = 0.0 if sapc > -0.1 else sapc + 0.027
    return output * 100.0
