from pathlib import Path

SENTENCE = (
    "When Wi-Fi dies, I will solemnly reboot the router, then rediscover "
    "books, sunlight, and conversations that never buffer."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_sentence(sentence: str) -> None:
    """Enforce the bounty format: one non-empty line of 1-240 characters."""
    assert sentence == sentence.strip(), "Sentence must not have outer whitespace."
    assert 1 <= len(sentence) <= 240, "Sentence must be 1-240 characters."
    assert "\n" not in sentence and "\r" not in sentence, "Sentence must be one line."
    assert sentence.endswith((".", "!", "?")), "Sentence must end with punctuation."


def main() -> None:
    validate_sentence(SENTENCE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")

    # Verify the file on disk round-trips exactly, with no added newline.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == SENTENCE, "Written entry does not match the sentence."
    validate_sentence(written)

    print(SENTENCE)


if __name__ == "__main__":
    main()
