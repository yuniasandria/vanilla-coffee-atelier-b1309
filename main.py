import os

CANDIDATES = [
    (
        "Kitchen Perfumery: Inspired by Black Opium (not an exact dupe)\n"
        "100g batch: make 20g concentrate, then dilute.\n"
        "Weigh base-to-top, heaviest first to anchor it: patchouli 2.0g, cedarwood 1.5g, "
        "vanilla absolute 4.5g, black coffee oil 5.0g, jasmine absolute 2.5g, "
        "orange blossom absolute 2.0g, pear oil 1.5g, pink pepper oil 1.0g = 20.0g.\n"
        "Add in that order on a 0.01g scale to a glass beaker, stirring 30 seconds after each. "
        "Seal 72 hours in the dark. Add perfumer's alcohol 80.0g (total 100.0g), stir 2 minutes, funnel into dark glass.\n"
        "Macerate 14 days away from heat/light; shake 10 seconds daily on days 1-7, then every other day. "
        "Test on paper days 7 and 14: coffee-vanilla lead, jasmine/orange blossom bloom mid-way, "
        "pear/pink pepper only lift the opening.\n"
        "Safety: patch-test one spray on the inner elbow, wait 24 hours, stop and wash off if irritated. "
        "Follow supplier skin-use limits; external use only, avoid eyes/flames, never ingest. Label date and ingredients."
    ),
    (
        "Kitchen Perfumery: Inspired by Black Opium (not an exact dupe)\n"
        "Small 100g batch: 20g concentrate, then dilute.\n"
        "Weigh base-to-top so heavy notes settle first: patchouli oil 2.5g, cedarwood oil 2.0g, "
        "vanilla absolute 5.0g, black coffee oil 4.0g, jasmine absolute 2.0g, orange blossom absolute 1.5g, "
        "pear fragrance oil 2.0g, pink pepper oil 1.0g. Concentrate total: 20.0g.\n"
        "Add in order to a glass beaker on a 0.01g scale, stirring 30 seconds each time. Seal 48 hours, "
        "then add perfumer's alcohol 80.0g (batch total 100.0g) and bottle in dark glass.\n"
        "Macerate 10 days in the dark, shaking 10 seconds daily; test on paper on days 5 and 10. "
        "Expect a sweeter vanilla-pear opening over coffee, jasmine, orange blossom, patchouli, and cedar.\n"
        "Safety: patch-test on the inner elbow for 24 hours before wearing. Respect supplier skin-use limits, "
        "avoid eyes and flames, do not ingest, and label the bottle with date and ingredients."
    ),
    (
        "Kitchen Perfumery: Inspired by Black Opium (not an exact dupe)\n"
        "Small 100g batch: 20g concentrate, then dilute.\n"
        "Weigh base-to-top, woods first for structure: patchouli oil 1.5g, cedarwood oil 2.5g, "
        "vanilla absolute 3.5g, black coffee oil 6.0g, jasmine absolute 3.0g, orange blossom absolute 2.0g, "
        "pear fragrance oil 0.5g, pink pepper oil 1.0g. Concentrate total: 20.0g.\n"
        "Add in order to a glass beaker on a 0.01g scale, stirring 30 seconds after each. Seal and rest 72 hours, "
        "then add perfumer's alcohol 80.0g (batch total 100.0g), stir 2 minutes, and bottle in dark glass.\n"
        "Macerate 21 days away from light, shaking 10 seconds every other day; test on paper on days 7, 14, and 21. "
        "This version is darker and more coffee-led, with white flowers over patchouli and cedar.\n"
        "Safety: patch-test one spray on the inner elbow and wait 24 hours. Check supplier skin-use limits, "
        "keep from eyes/flames, never ingest, and label with date and ingredients."
    ),
]

SELECTED_INDEX = 0


def output_path():
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return os.path.join(".", "entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CANDIDATES[SELECTED_INDEX] + "\n")


if __name__ == "__main__":
    main()
