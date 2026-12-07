from pathlib import Path

roast = "My chatbot remembers every capitalized word, so I typed ‘Thanks, Mom’ and now Thanks is in my family tree."
Path("/output/entry.txt").write_text(roast, encoding="utf-8")
