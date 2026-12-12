"""Fixed, data-free child for ordinary process lifecycle checks only."""
import sys
import time

if __name__ == "__main__":
    mode, = sys.argv[1:]
    if mode == "timeout":
        time.sleep(20)
    elif mode == "crash":
        sys.exit(2)
    elif mode == "oversize":
        sys.stdout.buffer.write(b"x" * 32769)
    elif mode == "invalid":
        print("{")
    elif mode == "ok":
        print('{"probe":"ok"}')
    else:
        sys.exit(3)
