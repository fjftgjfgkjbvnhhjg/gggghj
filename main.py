import os, sys, base64
from cryptography.fernet import Fernet

_here = os.path.dirname(os.path.abspath(__file__))

def _load_key():
    with open(os.path.join(_here, "_k.bin"), "r") as fh:
        a, b = fh.read().splitlines()
    return base64.b64decode(a[::-1] + b)

def _load_payload():
    with open(os.path.join(_here, "_data.bin"), "r") as fh:
        return base64.b64decode("".join(fh.read().splitlines()))

def _run():
    key = _load_key()
    blob = _load_payload()
    src = Fernet(key).decrypt(blob)
    g = {"__name__": "__main__", "__file__": os.path.join(_here, "main.py")}
    code = compile(src, "<app>", "exec")
    exec(code, g)

if __name__ == "__main__":
    _run()
