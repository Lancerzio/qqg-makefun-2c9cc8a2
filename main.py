from pathlib import Path

OUTPUT = Path("/output/entry.txt")
ROAST = (
    "My chatbot remembers every capitalized word, so I typed ‘Thanks, Mom’ "
    "and now Thanks is in my family tree."
)

OUTPUT.write_text(ROAST, encoding="utf-8")
