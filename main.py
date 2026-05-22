import argparse
import save_dbscript

def parse_args():
    parser = argparse.ArgumentParser(description="PyBI main entry point")
    parser.add_argument("--name", default="PyBI", help="Name to greet")
    return parser.parse_args()


def main():
    args = parse_args()
    print(f"Hello, {args.name}! This is the PyBI main script.")
    save_dbscript.save_dbscript()

if __name__ == "__main__":
    main()
