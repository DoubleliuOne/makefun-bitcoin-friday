from pathlib import Path

LINE = "BTC closes Friday Dec 18 at $48,640: ETF inflows turned positive after a six-week bleed, but Friday's outflow says dip-buyers, not chasers, set the price."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
