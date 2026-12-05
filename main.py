# World News — 5 December 2026, in one image (make.fun news-image-20261205).
# Saturday 5 December 2026: 48 stories, 6 regions, 12 fields. Headline: Bitcoin
# crashes below $44,000, touching about $41,541 on Binance and $41,666 on
# Bitstamp — its lowest since early 2024 — and stays under $44,000 into
# Saturday, with about $3.6 billion of liquidations. Twelve scenes (Hormuz,
# Fujian, Reko Diq, Kyiv, Fort Hood, space weapon, Nvidia, Senkaku, Tunisia,
# Gaza, G20, Cuba) plus 35 more stories, a world map, a UTC timeline and a
# date check that names the cross-day items honestly: the flash-crash low was
# Friday evening US time (late 4 Dec UTC), and the 5 Dec UTC fact is bitcoin
# trading below $44,000 in the early hours. The entry is the PNG beside this
# file; this program only copies it to /output/entry.png, so two runs write
# byte-identical output. No network.
# Run locally with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import os
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / "entry.png", out_dir / "entry.png")
