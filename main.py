import os

TEXT = """ElevatorOffice moves your desk into the building elevator, so you are at work the moment the doors open. One tap relocates your chair, laptop, and coffee to floor three and a half.
- Desk installed in the office elevator
- Commute ends when the doors open
- Meetings board your office by pressing up
Download ElevatorOffice and arrive by standing still."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
