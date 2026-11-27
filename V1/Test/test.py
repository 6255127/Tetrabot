# tetrabot desktop app - sends commands over usb and draws what the robot is (probably) doing
# needs:  pip install pyserial
import tkinter as tk
from tkinter import ttk
import serial, serial.tools.list_ports
import threading, queue, time, math

TEXT = {
    "manual": "holding a manual pose",
    "stand": "standing still",
    "fwd": "walking forward",
    "back": "walking backward",
    "left": "turning left",
    "right": "turning right",
}


# ---------- tiny 3d engine (no extra libs, just tk canvas) ----------
# axes: x = right, y = front of robot, z = up, units are mm
LEG_DEF = [(-1, 1), (1, 1), (-1, -1), (1, -1)]   # FL FR BL BR -> (side, front/back)
BLADE = [(14, 14), (-14, 14), (-14, -14), (-8, -20), (-3, -28), (-1, -40), (-1, -53),
         (2, -58), (7, -55), (11, -46), (14, -30)]   # leg blade outline (outward, up)
GROUND_Z = -54
C_PLATE, C_BLADE, C_BRACKET, C_SERVO = "#8ab8d8", "#6f93ad", "#e07b00", "#777777"


def vadd(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def vsub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def vmul(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def vdot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def vcross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def vnorm(a):
    l = math.sqrt(vdot(a, a)) or 1.0
    return (a[0] / l, a[1] / l, a[2] / l)
def rz(p, a):
    c, s = math.cos(a), math.sin(a)
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2])


def box(c, axes, half, col):
    # 6 faces of a box, axes = 3 unit vectors, half = half sizes
    pts = []
    for i in (-1, 1):
        for j in (-1, 1):
            for k in (-1, 1):
                p = vadd(c, vadd(vmul(axes[0], i * half[0]), vadd(vmul(axes[1], j * half[1]), vmul(axes[2], k * half[2]))))
                pts.append(p)
    idx = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    return [([pts[i] for i in f], col) for f in idx]


def seg(p0, p1, w, h, col):
    # a bar between two points
    u = vnorm(vsub(p1, p0))
    ref = (0, 0, 1) if abs(u[2]) < 0.9 else (1, 0, 0)
    v = vnorm(vcross(u, ref))
    wv = vcross(u, v)
    mid = vmul(vadd(p0, p1), 0.5)
    ln = math.sqrt(vdot(vsub(p1, p0), vsub(p1, p0)))
    return box(mid, (u, v, wv), (ln / 2, w / 2, h / 2), col)


def build_scene(ang):
    """returns (faces, feet). faces = [(points, color)], feet = [(point, lifted)]"""
    faces = []
    feet = []
    # body plate 70 x 110, 3mm thick, made of small tiles so depth sorting works
    for i in range(7):
        for j in range(11):
            x0, y0 = -35 + i * 10, -55 + j * 10
            if math.hypot(x0 + 5, y0 + 5) < 14:      # hole in the middle
                continue
            for z in (0, -3):
                faces.append(([(x0, y0, z), (x0 + 10, y0, z), (x0 + 10, y0 + 10, z), (x0, y0 + 10, z)], C_PLATE))
    faces += box((0, 55, -1.5), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (35, 0.1, 1.5), C_PLATE)
    faces += box((0, -55, -1.5), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (35, 0.1, 1.5), C_PLATE)
    faces += box((35, 0, -1.5), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (0.1, 55, 1.5), C_PLATE)
    faces += box((-35, 0, -1.5), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (0.1, 55, 1.5), C_PLATE)
    # little arrow so you can see the front
    faces.append(([(-8, 38, 0.3), (8, 38, 0.3), (0, 52, 0.3)], "#3b6e91"))

    for n, (sx, sy) in enumerate(LEG_DEF):
        hip, knee = ang[n * 2], ang[n * 2 + 1]
        H = (sx * 26, sy * 38, 0)
        d0 = vnorm((sx * 0.65, sy * 0.76, 0))
        side0 = (-d0[1], d0[0], 0)
        # hip servo (fixed to the plate) + horn
        faces += box(vadd(H, vadd(vmul(d0, -5), (0, 0, -1))), (d0, side0, (0, 0, 1)), (11.5, 6, 11), C_SERVO)
        faces += box((H[0], H[1], 12.5), (d0, side0, (0, 0, 1)), (4, 4, 2.5), "#444444")

        alpha = math.radians((hip - 90) * sx)     # hip > 90 swings the foot forward
        d = rz(d0, alpha)
        e = rz((1, 0, 0), alpha)
        s = rz((0, sy, 0), alpha)                 # knee shaft points outward front/back
        A = vadd(H, vadd(vmul(d, 38), (0, 0, 15)))
        K = vsub(A, (0, 0, 11))                   # tip of the knee shaft
        # orange bracket: arm + vertical plate that holds the shaft
        faces += seg((H[0], H[1], 15), A, 8, 2.5, C_BRACKET)
        faces += box(vsub(vmul(vadd(A, K), 0.5), vmul(s, 0)), (e, s, (0, 0, 1)), (5, 1.2, 6), C_BRACKET)

        # blade + knee servo turn together around the shaft
        phi = math.radians(knee - 90)
        cp, sp = math.cos(phi), math.sin(phi)
        Ad = vadd(vmul(e, cp), (0, 0, sx * sp))
        Bd = vadd(vmul(e, -sx * sp), (0, 0, cp))

        def P(a, b, t):
            return vadd(K, vadd(vmul(Ad, sx * a), vadd(vmul(Bd, b), vmul(s, t))))
        faces += box(P(0, 0, -14), (Ad, s, Bd), (6, 11, 11.5), C_SERVO) if False else \
            box(vadd(K, vadd(vmul(s, -14), (0, 0, 0))), (Ad, s, Bd), (6, 11, 11.5), C_SERVO)
        t1, t2 = -10.5, -13.5
        faces.append(([P(a, b, t1) for a, b in BLADE], C_BLADE))
        faces.append(([P(a, b, t2) for a, b in BLADE], C_BLADE))
        for i in range(len(BLADE)):
            a0, b0 = BLADE[i]
            a1, b1 = BLADE[(i + 1) % len(BLADE)]
            faces.append(([P(a0, b0, t1), P(a1, b1, t1), P(a1, b1, t2), P(a0, b0, t2)], C_BLADE))
        tip = P(3, -58, (t1 + t2) / 2)
        feet.append((tip, tip[2] > GROUND_Z + 6))
    return faces, feet


def shade(col, k):
    r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    return "#%02x%02x%02x" % (min(255, int(r * k)), min(255, int(g * k)), min(255, int(b * k)))


class App:
    def __init__(self, root):
        self.root = root
        root.title("Tetrabot control")
        self.ser = None
        self.q = queue.Queue()
        self.running = False
        self.tele = None          # last telemetry dict
        self.last_tele = 0
        self.last_sent = [0] * 8
        self.sim_gait = "stand"    # used when no robot is plugged in
        self.sim_ang = [90] * 8
        self.sim_t0 = time.time()

        # top bar: port + connect
        top = ttk.Frame(root); top.pack(fill="x", padx=8, pady=6)
        self.port_var = tk.StringVar()
        self.port_box = ttk.Combobox(top, textvariable=self.port_var, width=20)
        self.port_box.pack(side="left")
        ttk.Button(top, text="refresh", command=self.refresh_ports).pack(side="left", padx=3)
        self.conn_btn = ttk.Button(top, text="connect", command=self.toggle_connect)
        self.conn_btn.pack(side="left", padx=3)
        self.rail_var = tk.IntVar()
        ttk.Checkbutton(top, text="servo power", variable=self.rail_var, command=self.on_rail).pack(side="left", padx=12)

        mid = ttk.Frame(root); mid.pack(fill="both", expand=True, padx=8)

        # left: canvas with the robot
        self.cv = tk.Canvas(mid, width=520, height=470, bg="#1e1e1e")
        self.cv.pack(side="left")
        self.yaw, self.pitch, self.zoom = -0.6, 0.45, 2.6     # camera
        self.cv.bind("<Button-1>", self.m_down)
        self.cv.bind("<B1-Motion>", self.m_drag)
        self.cv.bind("<MouseWheel>", lambda e: self.m_zoom(1.08 if e.delta > 0 else 0.92))
        self.cv.bind("<Button-4>", lambda e: self.m_zoom(1.08))
        self.cv.bind("<Button-5>", lambda e: self.m_zoom(0.92))

        # right: buttons + sliders
        right = ttk.Frame(mid); right.pack(side="left", padx=10, fill="y")
        pad = ttk.Frame(right); pad.pack()
        ttk.Button(pad, text="forward", command=lambda: self.gait("fwd")).grid(row=0, column=1)
        ttk.Button(pad, text="left", command=lambda: self.gait("left")).grid(row=1, column=0)
        ttk.Button(pad, text="STAND", command=lambda: self.gait("stand")).grid(row=1, column=1)
        ttk.Button(pad, text="right", command=lambda: self.gait("right")).grid(row=1, column=2)
        ttk.Button(pad, text="back", command=lambda: self.gait("back")).grid(row=2, column=1)
        ttk.Label(right, text="arrow keys / space also work").pack(pady=2)

        spd = ttk.Frame(right); spd.pack(pady=4)
        ttk.Label(spd, text="speed").pack(side="left")
        self.speed = tk.DoubleVar(value=0.8)
        ttk.Scale(spd, from_=0.2, to=2.0, variable=self.speed, length=130).pack(side="left")

        self.sliders = []
        names = ["FL hip", "FL knee", "FR hip", "FR knee", "BL hip", "BL knee", "BR hip", "BR knee"]
        for i, n in enumerate(names):
            f = ttk.Frame(right); f.pack(fill="x")
            ttk.Label(f, text=n, width=8).pack(side="left")
            s = tk.Scale(f, from_=0, to=180, orient="horizontal", length=150, showvalue=True,
                         command=lambda v, i=i: self.on_slider(i, v))
            s.set(90); s.pack(side="left")
            self.sliders.append(s)

        # status
        self.status = tk.StringVar(value="not connected")
        tk.Label(root, textvariable=self.status, font=("Arial", 13, "bold"), anchor="w", justify="left").pack(fill="x", padx=8, pady=4)
        self.log = tk.Text(root, height=5, state="disabled")
        self.log.pack(fill="x", padx=8, pady=(0, 8))

        for k, g in (("<Up>", "fwd"), ("<Down>", "back"), ("<Left>", "left"), ("<Right>", "right"), ("<space>", "stand")):
            root.bind(k, lambda e, g=g: self.gait(g))

        self.refresh_ports()
        self.tick()
        self.ping_loop()

    # ---------- serial stuff ----------
    def refresh_ports(self):
        ports = [p.device for p in serial.tools.list_ports.comports()]
        self.port_box["values"] = ports
        if ports and not self.port_var.get():
            self.port_var.set(ports[0])

    def toggle_connect(self):
        if self.ser:
            self.disconnect()
            return
        try:
            self.ser = serial.Serial(self.port_var.get(), 115200, timeout=0.2)
        except Exception as e:
            self.say("cant open port: %s" % e)
            return
        self.running = True
        threading.Thread(target=self.reader, daemon=True).start()
        self.conn_btn.config(text="disconnect")
        self.say("connected")

    def disconnect(self):
        self.running = False
        try:
            if self.ser:
                self.send("G stand")
                self.ser.close()
        except Exception:
            pass
        self.ser = None
        self.conn_btn.config(text="connect")
        self.tele = None

    def send(self, line):
        if not self.ser:
            return
        try:
            self.ser.write((line + "\n").encode())
        except Exception as e:
            self.say("write failed: %s" % e)
            self.disconnect()

    def reader(self):
        # runs in a thread, only puts stuff in the queue
        while self.running:
            try:
                line = self.ser.readline().decode(errors="ignore").strip()
            except Exception:
                self.q.put(("lost", ""))
                return
            if line:
                self.q.put(("line", line))

    def ping_loop(self):
        self.send("PING")      # keeps the robots watchdog happy
        self.root.after(1000, self.ping_loop)

    # ---------- commands ----------
    def gait(self, name):
        if not self.ser:                  # no robot -> just move the 3d model
            self.sim_gait = name
            self.sim_t0 = time.time()
            return
        self.send("G %s %.2f" % (name, self.speed.get()))

    def on_rail(self):
        self.send("EN %d" % self.rail_var.get())

    def on_slider(self, i, v):
        v = int(float(v))
        if not self.ser:
            self.sim_ang[i] = v
            self.sim_gait = "manual"
            return
        if v != self.last_sent[i]:
            self.last_sent[i] = v
            self.send("S %d %d" % (i, v))

    # ---------- ui ----------
    def say(self, txt):
        self.log.config(state="normal")
        self.log.insert("end", txt + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def parse(self, line):
        if line.startswith("T,"):
            p = line.split(",")
            try:
                self.tele = dict(gait=p[2], rail=int(p[3]), vbat=float(p[4]), amps=float(p[5]),
                                 ang=[int(x) for x in p[6:14]])
                self.last_tele = time.time()
            except (ValueError, IndexError):
                pass
        elif line != "PONG" and line != "OK":
            self.say(line)

    def tick(self):
        while not self.q.empty():
            kind, line = self.q.get()
            if kind == "lost":
                self.say("lost the usb connection")
                self.disconnect()
            else:
                self.parse(line)
        self.draw()
        self.root.after(50, self.tick)

    def sim_angles(self):
        # same gait maths as the firmware, so the model moves without the robot
        g = self.sim_gait
        if g == "manual":
            return self.sim_ang
        if g == "stand":
            return [90] * 8
        t = (time.time() - self.sim_t0) * self.speed.get() * 2 * math.pi
        out = []
        for leg in range(4):
            right = leg in (1, 3)
            ph = t + (math.pi if leg in (1, 2) else 0)
            d = -1 if g == "back" else 1
            if g == "left" and not right: d = -1
            if g == "right" and right: d = -1
            out += [90 + d * 25 * math.sin(ph), 90 + 25 * max(0, math.cos(ph))]
        return out

    def m_down(self, e):
        self.mx, self.my = e.x, e.y

    def m_drag(self, e):
        # drag = rotate the view
        self.yaw += (e.x - self.mx) * 0.01
        self.pitch = max(0.05, min(1.5, self.pitch + (e.y - self.my) * 0.01))
        self.mx, self.my = e.x, e.y

    def m_zoom(self, k):
        self.zoom = max(1.0, min(6.0, self.zoom * k))

    def proj(self, p):
        x, y, z = p[0], p[1], p[2] + 20
        c, s = math.cos(self.yaw), math.sin(self.yaw)
        x1, y1 = x * c - y * s, x * s + y * c
        cp, sp = math.cos(self.pitch), math.sin(self.pitch)
        return 260 + self.zoom * x1, 250 - self.zoom * (y1 * sp + z * cp), y1 * cp - z * sp

    def draw(self):
        c = self.cv
        c.delete("all")
        alive = self.tele is not None and time.time() - self.last_tele < 1.0
        t = self.tele
        simulating = self.ser is None
        if alive:
            ang = t["ang"]
        elif simulating:
            ang = self.sim_angles()
        else:
            ang = [90] * 8

        # ground
        g = [self.proj(p)[:2] for p in [(-110, -110, GROUND_Z), (110, -110, GROUND_Z), (110, 110, GROUND_Z), (-110, 110, GROUND_Z)]]
        c.create_polygon(g, fill="#262626", outline="#444")
        for v in range(-110, 111, 55):
            c.create_line(*self.proj((v, -110, GROUND_Z))[:2], *self.proj((v, 110, GROUND_Z))[:2], fill="#333")
            c.create_line(*self.proj((-110, v, GROUND_Z))[:2], *self.proj((110, v, GROUND_Z))[:2], fill="#333")

        faces, feet = build_scene(ang)
        light = vnorm((0.4, -0.5, 0.8))
        out = []
        for pts, col in faces:
            pp = [self.proj(p) for p in pts]
            n = vnorm(vcross(vsub(pts[1], pts[0]), vsub(pts[2], pts[0])))
            k = 0.55 + 0.45 * abs(vdot(n, light))
            out.append((sum(q[2] for q in pp) / len(pp), [q[:2] for q in pp], shade(col, k)))
        out.sort(key=lambda f: -f[0])
        for _, poly, col in out:
            c.create_polygon(poly, fill=col, outline="#1a1a1a")
        for tip, lifted in feet:
            x, y, _ = self.proj(tip)
            col = "#ffb300" if lifted else "#67c23a"
            c.create_oval(x - 5, y - 5, x + 5, y + 5, fill=col, outline="")
        c.create_text(8, 8, anchor="nw", fill="#777", text="drag = rotate, wheel = zoom\norange foot = lifted")

        if not alive:
            if simulating:
                self.status.set("SIMULATION (no robot connected): %s" % TEXT.get(self.sim_gait, self.sim_gait))
            else:
                self.status.set("no data from robot")
            return
        pct = max(0, min(100, (t["vbat"] - 6.4) / 2.0 * 100))   # rough 2S li-ion %
        if not t["rail"]:
            what = "servo power is OFF, legs are limp"
        else:
            what = TEXT.get(t["gait"], t["gait"])
        warn = "   LOW BATTERY!" if t["vbat"] < 6.6 and t["vbat"] > 3 else ""
        self.status.set("Robot is %s\nbattery %.2fV (~%d%%)   servo current %.2fA%s" % (what, t["vbat"], pct, t["amps"], warn))
        self.rail_var.set(t["rail"])


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()