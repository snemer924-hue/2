#!/usr/bin/env python3
"""Generate phone numbers similar to a provided Israeli sample list.

The script prompts the user for the amount of numbers to generate, produces
numbers that share the same prefixes as the supplied sample data, prints the
results to the terminal, and stores them in ``generated_numbers.txt``.
"""
from __future__ import annotations

import random
from pathlib import Path

# A small representative subset of the sample numbers supplied by the user.
# The generator keeps the first six digits (9725X) from these samples and
# randomises the remaining digits so that the overall structure of the numbers
# matches the examples.
SAMPLE_NUMBERS = [
    "+972542300242",
    "+972544486328",
    "+972542195427",
    "+972505760731",
    "+972507828823",
    "+972509019034",
    "+972547213555",
    "+972587090405",
    "+972535214212",
    "+972545558019",
    "+972533361474",
    "+972505655255",
    "+972587009007",
    "+972544260217",
    "+972545748522",
    "+972546613006",
    "+972509900510",
    "+972542343516",
    "+972502343635",
    "+972545613763",
]

OUTPUT_FILE = Path("generated_numbers.txt")


def normalise(number: str) -> str:
    """Return a digits-only variant (without the leading '+')."""
    return number.replace("+", "")


def pick_prefix() -> str:
    """Pick a random prefix from the sample numbers."""
    digits_only = normalise(random.choice(SAMPLE_NUMBERS))
    # Keep the first six digits. This corresponds to ``9725X`` which represents
    # the mobile operator prefix in Israel. Using the same prefix ensures the
    # generated numbers remain similar to the provided examples.
    return digits_only[:6]


def generate_number() -> str:
    prefix = pick_prefix()
    remaining_length = 12 - len(prefix)  # Israeli mobile numbers have 12 digits
    random_suffix = "".join(random.choices("0123456789", k=remaining_length))
    return "+" + prefix + random_suffix


def read_user_count() -> int:
    while True:
        try:
            raw_value = input("عدد الارقام المطلوب توليدها: ").strip()
            count = int(raw_value)
        except ValueError:
            print("❌ الرجاء إدخال رقم صحيح.")
            continue
        if count <= 0:
            print("❌ الرجاء إدخال رقم أكبر من الصفر.")
            continue
        return count


def main() -> None:
    count = read_user_count()
    generated = [generate_number() for _ in range(count)]

    OUTPUT_FILE.write_text("\n".join(generated) + "\n", encoding="utf-8")

    print("\n✅ تم توليد الارقام التالية:")
    for number in generated:
        print(number)
    print(f"\n💾 تم حفظ النتائج في الملف: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    main()
