"""Your own camera monitor. Runs on your computer, with the cameras you already have. MIT, made by RUMI (rumigroup.co).
python app.py check              is this computer ready?
python app.py test   [folder]    can it open each camera? (never prints your camera links)
python app.py names  [folder]    what does it see on each camera right now?
python app.py run    [folder]    start, then open http://localhost:8790
folder holds cameras.json (default: camera-monitor in your home folder)."""
import csv, json, os, sys, threading, time, urllib.request
from collections import Counter
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
os.environ.setdefault("OPENCV_LOG_LEVEL", "OFF"); os.environ.setdefault("OPENCV_FFMPEG_LOGLEVEL", "-8")   # a failed link must not print its password
os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp|timeout;8000000")
HERE = os.path.dirname(os.path.abspath(__file__)); PEOPLE = {"person", "man", "woman", "boy", "girl", "child", "builder", "worker", "customer", "chef", "waiter", "cashier"}
MODELS, LOG, STATE = {}, [], {}

class Eye(threading.Thread):
    """Keeps only the newest picture from one camera, and reconnects by itself."""
    def __init__(s, cam): super().__init__(daemon=True); s.cam, s.frame, s.at = cam, None, 0; s.start()
    def live(s): return s.frame is not None and time.time() - s.at < 15
    def run(s):
        import cv2
        src = s.cam["source"]; isfile = isinstance(src, str) and os.path.exists(src)
        while True:
            cap = cv2.VideoCapture(src) if isfile or isinstance(src, int) else cv2.VideoCapture(src, cv2.CAP_FFMPEG, [cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 8000, cv2.CAP_PROP_READ_TIMEOUT_MSEC, 8000]); fps = cap.get(cv2.CAP_PROP_FPS); fps = fps if 1 <= fps <= 120 else 25; step, n = max(1, round(fps / 4)), 0
            while cap.grab():
                n += 1
                if n % step == 0:
                    ok, f = cap.retrieve()
                    if ok: s.frame, s.at = cv2.resize(f, (1280, round(1280 * f.shape[0] / f.shape[1]))), time.time()
                if isfile: time.sleep(1 / fps)            # play a test video at normal speed
            cap.release()
            if not isfile: time.sleep(5)

def see(cfg, folder, cam, img):
    name = cam.get("model", "yolo11s.pt")
    if name not in MODELS:
        from ultralytics import YOLO
        MODELS[name] = YOLO(os.path.join(cfg.get("models") or folder, name))      # downloads itself the first time
    r = MODELS[name](img, imgsz=cam.get("size", 640), conf=cam.get("sure", .35), agnostic_nms=True, iou=.5, verbose=False)[0]
    return [(r.names[int(c)], *map(float, b)) for b, c in zip(r.boxes.xyxy.tolist(), r.boxes.cls.tolist())]

def gaps(img, spots, dark=62, plain=7, part=.35):
    """Shelf spots that look empty: mostly dark, plain and without colour. spots = [[left, top, right, bottom], ...] from 0 to 1."""
    import cv2, numpy as np
    h, w = img.shape[:2]; c = cv2.resize(img, (1280, round(1280 * h / w))); g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); h, w = g.shape; colour = cv2.boxFilter(c.max(2) - c.min(2), -1, (23, 23))
    busy = cv2.boxFilter(cv2.convertScaleAbs(cv2.Laplacian(cv2.GaussianBlur(g, (3, 3), 0), cv2.CV_16S)), -1, (23, 23)); empty = (busy < plain) & (cv2.boxFilter(g, -1, (23, 23)) < dark) & (colour < 40)
    return [s for s in spots if (e := empty[int(s[1] * h):int(s[3] * h), int(s[0] * w):int(s[2] * w)]).size and e.mean() > part]

def on_duty(rule, now=None):
    """between: ["22:00", "06:00"] = only at those hours. Works past midnight."""
    if not rule.get("between"): return True
    a, b = rule["between"]; t = now or datetime.now().strftime("%H:%M"); return a <= t < b if a <= b else t >= a or t < b

def check(cfg, folder, cam, eye):
    import cv2, numpy as np
    st = STATE[cam["name"]]
    if not eye.live():
        st.update(now=None, since=None)
        if eye.at and time.time() - eye.at > cfg.get("offline_seconds", 60) and not st.get("lost"): st["lost"] = True; tell(cfg, cam["name"], "camera is offline. Please check it.")
        return
    if st.pop("lost", None): tell(cfg, cam["name"], "camera is back.")
    img = eye.frame.copy(); h, w = img.shape[:2]; found = see(cfg, folder, cam, img)
    zone = np.array([[x * w, y * h] for x, y in cam.get("zone") or [[0, 0], [1, 0], [1, 1], [0, 1]]], np.float32)
    for n, x1, y1, x2, y2 in found:                       # blur heads before anything is shown
        if n in PEOPLE:
            p = (x2 - x1) * .1; a, b, c, d = int(max(0, x1 - p)), int(max(0, y1 - 8)), int(min(w, x2 + p)), int(min(h, y1 + max((y2 - y1) * .34, min(x2 - x1, y2 - y1) * .5)))
            if c - a > 3 and d - b > 3: img[b:d, a:c] = cv2.resize(cv2.resize(img[b:d, a:c], (4, 3), interpolation=cv2.INTER_AREA), (c - a, d - b))
    if cam.get("spots"):                                  # shelf mode: count the empty spots, green = has stock
        for x1, y1, x2, y2 in cam["spots"]: cv2.rectangle(img, (int(x1 * w), int(y1 * h)), (int(x2 * w), int(y2 * h)), (90, 220, 60), 2)
        mine = [("gap", x1 * w, y1 * h, x2 * w, y2 * h) for x1, y1, x2, y2 in gaps(eye.frame, cam["spots"], cam.get("dark", 62), cam.get("plain", 7), cam.get("part", .35))]
    else: mine = [f for f in found if f[0] in cam["count"] and cv2.pointPolygonTest(zone, ((f[1] + f[3]) / 2, f[4] - 2), False) >= 0]
    if cam.get("zone"): cv2.polylines(img, [zone.astype(int)], True, (77, 192, 255), 2)
    for i, (n, x1, y1, x2, y2) in enumerate(mine, 1):
        cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), (60, 80, 255) if n == "gap" else (90, 220, 60), 3); cv2.putText(img, str(i), (int(x1) + 5, int(y1) + 30), 0, 1, (255, 255, 255), 3)
    n = len(mine); st.update(now=n, jpg=cv2.imencode(".jpg", img, [1, 80])[1].tobytes()); rule = cam.get("alert")
    if not rule: return
    hit = n > rule["more_than"] and on_duty(rule); st["since"] = (st.get("since") or time.time()) if hit else None
    if hit and time.time() - st["since"] >= rule.get("for_seconds", 5) and time.time() - st.get("told", 0) > cfg.get("quiet_seconds", 300):
        st["told"] = time.time(); tell(cfg, cam["name"], rule["say"].replace("{n}", str(n)))

def tell(cfg, cam, text):
    LOG.insert(0, dict(time=datetime.now().strftime("%H:%M:%S"), cam=cam, text=text)); del LOG[50:]; print("ALERT", cam, text, flush=True)
    if cfg.get("phone"):                                  # words and numbers only, never a picture
        def send():
            try: urllib.request.urlopen(urllib.request.Request(cfg["phone"], f"{cam}: {text}".encode(), {"Title": "My camera monitor"}), timeout=8).read()
            except Exception as e: print("could not send to phone:", type(e).__name__, flush=True)
        threading.Thread(target=send, daemon=True).start()

def work(cfg, folder, cams, eyes):
    minute = None
    while True:
        t0 = time.time()
        for cam, eye in zip(cams, eyes):
            try: check(cfg, folder, cam, eye)
            except Exception as e: print(cam["name"], "problem:", type(e).__name__, str(e)[:120], flush=True)
        STATE["_round"] = round(time.time() - t0, 1); m = datetime.now().strftime("%Y-%m-%d %H:%M")
        if m != minute:                                   # one line a minute, numbers only
            minute, p = m, os.path.join(folder, "counts.csv"); new = not os.path.exists(p)
            with open(p, "a", newline="", encoding="utf8") as f:
                o = csv.writer(f)
                if new: o.writerow(["time"] + [c["name"] for c in cams])
                o.writerow([m] + ["" if STATE[c["name"]].get("now") is None else STATE[c["name"]]["now"] for c in cams])
        time.sleep(.2)

def web(cams, eyes, port):
    class Web(BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s):
            p, kind = s.path.split("?")[0], "application/json"; k = int(p[5:]) if p.startswith("/cam/") and p[5:].isdigit() else -1
            if p == "/": body, kind = open(os.path.join(HERE, "page.html"), "rb").read(), "text/html; charset=utf-8"
            elif p == "/state": body = json.dumps(dict(cams=[dict(name=c["name"], what=c.get("what", ""), now=STATE[c["name"]].get("now"), ok=e.live(), alert=bool(STATE[c["name"]].get("since"))) for c, e in zip(cams, eyes)], log=LOG[:8], round=STATE.get("_round"))).encode()
            elif 0 <= k < len(cams) and STATE[cams[k]["name"]].get("jpg"): body, kind = STATE[cams[k]["name"]]["jpg"], "image/jpeg"
            else: s.send_response(404); s.end_headers(); return
            s.send_response(200); s.send_header("Content-Type", kind); s.send_header("Cache-Control", "no-store"); s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
    print(f"Open http://localhost:{port}", flush=True); ThreadingHTTPServer(("127.0.0.1", port), Web).serve_forever()    # only this computer can open it

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"; folder = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.path.expanduser("~"), "camera-monitor")
    if mode == "check":
        import importlib.util as u
        bad = [p for m, p in (("cv2", "opencv-python"), ("numpy", "numpy"), ("ultralytics", "ultralytics")) if not u.find_spec(m)]
        print("ok       Python", sys.version.split()[0] if sys.version_info >= (3, 9) else "is too old, needs 3.9 or newer"); print("MISSING  " + ", ".join(bad) + "   ->  python -m pip install " + " ".join(bad) if bad else "ok       opencv, numpy, ultralytics"); sys.exit(bool(bad))
    if mode not in ("run", "test", "names"): print(__doc__); sys.exit(2)
    cfg = json.load(open(os.path.join(folder, "cameras.json"), encoding="utf8")); cams = cfg["cameras"]; eyes = [Eye(c) for c in cams]
    for c in cams: STATE[c["name"]] = {}
    if mode in ("test", "names"):
        end = time.time() + 25
        while time.time() < end and not all(e.live() for e in eyes): time.sleep(.3)
        for c, e in zip(cams, eyes):
            if not e.live(): print(f"{c['name']}: NO PICTURE. Check the link, the camera login and that both are on the same network.", flush=True); continue
            print(f"{c['name']}: connected" + ("" if mode == "test" else ", sees " + (", ".join(f"{v} {k}" for k, v in Counter(f[0] for f in see(cfg, folder, c, e.frame)).most_common(12)) or "nothing it knows")), flush=True)
        os._exit(0 if all(e.live() for e in eyes) else 1)
    threading.Thread(target=work, args=(cfg, folder, cams, eyes), daemon=True).start(); web(cams, eyes, cfg.get("port", 8790))
if __name__ == "__main__": main()
