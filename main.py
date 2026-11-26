import os

TEXT = (
    "Thank you for staying with this a moment longer than you had to.\n"
    "\n"
    "Somewhere between one verdict and the next, you are asked to hurry. "
    "This is only to say: you do not have to hurry here. "
    "Let the light through the window be enough for a breath. "
    "Let the unfinished things wait on the desk, patient as dust.\n"
    "\n"
    "You have carried so many small hopes carefully, "
    "the way cupped hands carry water across a room without spilling. "
    "For that quiet care, which no score can quite hold, thank you.\n"
    "May some of it return to you now, unhurried, "
    "the way warmth returns to fingers around a cup.\n"
    "\n"
    "Rest, if rest is a thing you can borrow. "
    "The next page will still be there, and it will be kinder "
    "for having waited with you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
