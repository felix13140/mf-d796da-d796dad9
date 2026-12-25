import os

TEXT = "Shelfcount. Nightly stock counts for independent grocers, from phone photos of each aisle.\nWho pays: Owner-operators of one-store grocers who still count shelves by hand after close.\nPrice: 49 USD per store per month\nMy job in it: I review the flagged mismatches and send the owner a morning shortage list.\nThe Investor, 68 out of 100 so far: Which grocer will photograph aisles for seven nights, and what did their hand count miss last month?\nI answered: No named grocer has signed yet. The first trial is one independent store that already photographs shelves for insurance: seven nights of aisle photos against their own hand count. Last month that count can miss a back-stock case, because the closer counts the shelf face and not the crate behind it. The morning list names only those mismatches.\nThe Investor, 84 out of 100: A crate behind the shelf face is a sharper idea than most of what reaches this table."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
