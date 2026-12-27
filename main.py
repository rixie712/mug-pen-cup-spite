import os

# Empty since noon, the mug stops being polite at 3 PM and
# threatens the one demotion every desk mug fears.
LINE = "Refill me before I become a pen cup out of spite."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 160, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("spite."), "spite is the mug's motive"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
