"""Reading, fingerprinting, copying and backing up a Minecraft world folder. Never writes into the world it is given."""
import gzip, hashlib, os, struct, zipfile
def fingerprint(folder):
    """SHA-256 over the name and content of every file except the lock."""
    h, n, size = hashlib.sha256(), 0, 0
    for d, sub, files in os.walk(folder):
        sub.sort()
        for f in sorted(files):
            if f == "session.lock": continue
            p = os.path.join(d, f); h.update(os.path.relpath(p, folder).replace("\\", "/").encode()+b"\0")
            with open(p, "rb") as q:
                while b := q.read(1 << 20): h.update(b); size += len(b)
            n += 1
    return dict(sha256=h.hexdigest(), files=n, bytes=size)
def is_open(folder):
    """Minecraft holds a lock on session.lock as long as the world is open."""
    f = os.path.join(folder, "session.lock")
    if not os.path.exists(f): return False
    import msvcrt
    try:
        with open(f, "rb") as q: msvcrt.locking(q.fileno(), msvcrt.LK_NBLCK, 1); q.seek(0); msvcrt.locking(q.fileno(), msvcrt.LK_UNLCK, 1)
        return False
    except OSError: return True
def nbt(path):
    """A compressed NBT file as plain Python values."""
    b = gzip.decompress(open(path, "rb").read()); i = 0
    def take(f): nonlocal i; n = struct.calcsize(">"+f); r = struct.unpack(">"+f, b[i:i+n]); i += n; return r[0]
    def text(): nonlocal i; n = take("H"); r = b[i:i+n].decode("utf8", "replace"); i += n; return r
    def value(t):
        if t in (1, 2, 3, 4, 5, 6): return take({1: "b", 2: "h", 3: "i", 4: "q", 5: "f", 6: "d"}[t])
        if t in (7, 11, 12): return [take({7: "b", 11: "i", 12: "q"}[t]) for _ in range(take("i"))]
        if t == 8: return text()
        if t == 9: k, n = take("b"), take("i"); return [value(k) for _ in range(n)]
        d = {}
        while (k := take("b")): name = text(); d[name] = value(k)
        return d
    take("b"); text(); return value(10)
def backup(folder, target):
    """One zip with every file of the world and its fingerprint beside it; refuses to replace an older backup."""
    if os.path.exists(target): raise FileExistsError(target)
    print_ = fingerprint(folder); part = target+".part"
    with zipfile.ZipFile(part, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for d, sub, files in os.walk(folder):
            sub.sort()
            for f in sorted(files):
                if f != "session.lock": p = os.path.join(d, f); z.write(p, os.path.relpath(p, folder).replace("\\", "/"))
        for d, sub, files in os.walk(folder):
            if not files and not sub: z.writestr(zipfile.ZipInfo(os.path.relpath(d, folder).replace("\\", "/")+"/"), "")
    os.replace(part, target); h = hashlib.sha256(open(target, "rb").read()).hexdigest(); open(target+".sha256", "w", newline="\n").write(h+"  "+os.path.basename(target)+"\n"); return dict(file=os.path.basename(target), sha256=h, bytes=os.path.getsize(target), world=print_)
def restore(archive, folder):
    """Unpacks a backup into a new folder and returns the fingerprint of the result."""
    if os.path.exists(folder): raise FileExistsError(folder)
    line = open(archive+".sha256").read().split()[0]
    if hashlib.sha256(open(archive, "rb").read()).hexdigest() != line: raise ValueError("The backup is damaged: "+archive)
    with zipfile.ZipFile(archive) as z:
        if z.testzip(): raise ValueError("The backup is damaged: "+archive)
        z.extractall(folder)
    return fingerprint(folder)
