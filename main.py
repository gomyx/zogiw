"""zogiw - sig algo for TLS certificates, in Python"""
import sys

def run(args: list[str]) -> int:
    print("zogiw: sig-algo ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
