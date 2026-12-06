#!/usr/bin/env python3
"""Records asciiverse/hengband.cast, the catalog preview, at 100x30
(hub/RECORDING.md). Runs the staged game (asciiverse/stage.sh first) with a
scratch HOME and state folder, so no save of yours is touched. It shows
the title screen, makes a character (a Human Warrior named Terminus, the
suggested stats), steps out into Outpost, travels (`) to the nearest
dungeon entrance and goes down, then walks at the monsters there and
fights them (or picks up what lies about), and saves and quits (Ctrl-X).
A simple pilot reads the screen through pyte. About 50 s. Needs pyte.
Usage, from the repo root:
    sh asciiverse/build.sh && sh asciiverse/stage.sh
    python3 asciiverse/record-preview.py
TIMES=1 prints when each step happens; DUMP=1 also prints the screen."""
import os, pty, random, signal, struct, fcntl, select, shutil, tempfile, termios, time
import pyte

COLS, ROWS = 100, 30
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cast = os.path.join(root, "asciiverse", "hengband.cast")
home = tempfile.mkdtemp()
env = dict(os.environ, HOME=home, TERM="xterm-256color", COLORTERM="truecolor",
           LANG="C.UTF-8")
env["XDG_STATE_HOME"] = os.path.join(home, "state")
random.seed(4)


# ncurses draws runs of one character with REP (CSI n b), which pyte lacks
class Screen(pyte.Screen):
    last = " "
    def draw(self, data):
        if data: self.last = data[-1]
        super().draw(data)
    def rep(self, n=1, *args, **kwargs):
        self.draw(self.last * max(n, 1))

class Stream(pyte.ByteStream):
    csi = dict(pyte.ByteStream.csi, b="rep")

screen = Screen(COLS, ROWS)
stream = Stream(screen)

pid, fd = pty.fork()
if pid == 0:
    os.chdir(os.path.join(root, "stage"))   # the recording shows no local paths
    os.execvpe("asciinema", ["asciinema", "rec", "--overwrite", "-q", "-i", "2",
        "--window-size", f"{COLS}x{ROWS}", "--capture-env", "TERM,COLORTERM,LANG",
        "-c", "./hengband -n -uTerminus", cast], env)
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", ROWS, COLS, 0, 0))

done = False
def alive():
    global done
    if not done and os.waitpid(pid, os.WNOHANG)[0]: done = True
    return not done

def stop_game():
    """Last resort: end the game under asciinema so the recording closes
    instead of running on (and writing to the cast) after we leave."""
    kids, todo = [], [pid]
    while todo:
        p = todo.pop()
        try: ch = open(f"/proc/{p}/task/{p}/children").read().split()
        except OSError: ch = []
        kids += ch; todo += [int(c) for c in ch]
    for k in reversed(kids):
        try: os.kill(int(k), signal.SIGTERM)
        except ProcessLookupError: pass

def pump(t):
    end = time.time() + t
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.01)
        if r:
            try: stream.feed(os.read(fd, 65536))
            except OSError: return

def text():
    return "\n".join(screen.display)

T0 = time.time()
def dump(tag):
    if os.environ.get("TIMES") or os.environ.get("DUMP"):
        print(f"[{time.time() - T0:5.1f}s] {tag}", flush=True)
    if os.environ.get("DUMP"):
        print("\n".join(l.rstrip() for l in screen.display), flush=True)

def key(k, wait=0.3):
    os.write(fd, k); pump(wait)

def wait_for(s, limit=10.0):
    end = time.time() + limit
    while time.time() < end and alive() and s not in text():
        pump(0.1)
    return s in text()

def more():
    """Acknowledge any -more- prompts."""
    for _ in range(10):
        if "-more-" not in text(): return
        key(b"\x1b", 0.3)

# The map is right of the sidebar (13 columns) and below the message line;
# the bottom row is the status line.
MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 13, COLS, 1, ROWS - 1
STEP = {(-1, -1): b"7", (0, -1): b"8", (1, -1): b"9", (-1, 0): b"4",
        (1, 0): b"6", (-1, 1): b"1", (0, 1): b"2", (1, 1): b"3"}

def me():
    for y in range(MAP_Y0, MAP_Y1):
        x = screen.display[y].find("@", MAP_X0, MAP_X1)
        if x >= 0: return x, y
    return None

ITEMS = "|/\\!?=\"_-([])}{$,"

def items():
    """Objects lying on the map."""
    return [(x, y) for y in range(MAP_Y0, MAP_Y1)
            for x in range(MAP_X0, MAP_X1 - 1) if screen.display[y][x] in ITEMS]

def monsters():
    """Lone letters on the map: monsters (not words of a message)."""
    out = []
    for y in range(MAP_Y0, MAP_Y1):
        row = screen.display[y]
        for x in range(MAP_X0 + 1, MAP_X1 - 1):
            if row[x].isalpha() and not row[x - 1].isalpha() and not row[x + 1].isalpha():
                out.append((x, y))
    return out

# title
wait_for("Press any key", 10.0); pump(3.0); dump("title")
key(b" ", 1.5); more()          # past "Savefile does not exist"
key(b"b", 1.2)                  # Male
key(b"a", 0.8); key(b"\r", 1.2) # Human
key(b"a", 0.8); key(b"\r", 1.2) # Warrior
key(b"a", 0.8); key(b"\r", 1.5) # Ordinary
key(b"\x1b", 1.5); dump("autoroller")   # birth options as they are
for _ in range(8):              # the autoroller's suggested stats, then accept
    if "Enter to accept" in text(): break
    key(b"\r", 0.6)
pump(2.0); dump("character")
for _ in range(6):              # accept, keep the name, keep the background, begin
    if "AU " in text() and "LEVEL" in text(): break
    key(b"\r", 1.2)
more(); pump(2.0); dump("town")
# travel to the dungeon entrance: the cursor to it, then go
for _ in range(4):
    key(b"`", 0.6); key(b">", 0.4); key(b" ", 0.3)
    pump(4.0); more(); dump("stairs?")
    key(b">", 0.5)
    if wait_for("[y/n]", 3.0):
        key(b"y", 2.5); more(); break
    more()
more(); pump(1.0); dump("dungeon")
end = time.time() + float(os.environ.get("PLAY_SECONDS", 18))
while time.time() < end and alive():
    if "[y/n]" in text():
        key(b"n", 0.4); continue
    if "Select a point" in text() or "Direction" in text():
        key(b"\x1b", 0.4); continue
    more()
    if "You die" in text() or "Killed by" in text(): break
    at = me()
    if not at:
        key(b"\x1b", 0.3); continue
    near = monsters()
    if near:                    # walk at the nearest; walking into it attacks
        x, y = min(near, key=lambda m: max(abs(m[0] - at[0]), abs(m[1] - at[1])))
        d = ((x > at[0]) - (x < at[0]), (y > at[1]) - (y < at[1]))
    elif items():               # else pick up the nearest thing lying about
        x, y = min(items(), key=lambda m: max(abs(m[0] - at[0]), abs(m[1] - at[1])))
        d = ((x > at[0]) - (x < at[0]), (y > at[1]) - (y < at[1]))
        if d == (0, 0):
            key(b"g", 0.8); continue
    else:
        d = random.choice(list(STEP))
    key(STEP[d], 0.35)
pump(1.0); dump("end")
if alive():
    key(b"\x18", 2.0)           # Ctrl-X: save and quit
    more(); key(b"\r", 1.0)
for _ in range(30):
    if not alive(): break
    pump(0.2)
if alive():
    stop_game(); pump(1.0)
shutil.rmtree(home, ignore_errors=True)
