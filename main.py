import os

sentence = (
    "I did see you waving, but soup steam fogged my mirror, "
    "a kid yanked my stop cord like a slot machine, and my engine was coughing to catch the 8:07 timetable, "
    "so my brakes chose the next stop."
)

assert 1 <= len(sentence) <= 200
assert sentence.count(".") == 1 and sentence.endswith(".")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(sentence)

print(sentence)
