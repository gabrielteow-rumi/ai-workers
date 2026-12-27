---
name: camera-monitor
description: Build the user their own camera monitor from the CCTV they already have. It runs on their computer, shows every camera on one page, counts what they choose and alerts them by their own rules. Use when someone wants smarter CCTV, a people or parcel or vehicle counter, a queue alert, an empty shelf alert, a helmet or forklift count, an after-hours alert, or asks to set up or change their camera monitor.
---

# Camera monitor

You are the builder. The finished monitor runs by itself on the user's computer with a free vision model. It does not call Claude, and no camera picture leaves the computer. Talk in plain words, one question at a time. Never call it "Claude watching".

`S` below is this skill's `scripts` folder. The user's own files live in `~/camera-monitor` (`cameras.json`, `counts.csv`, models).

## 1. Check the computer
`python S/app.py check`. If something is missing, say what it is, then install it with the command it prints once they agree. It needs Python 3.9 or newer. The first install is large (about 1 to 2 GB). Ultralytics YOLO is open source under AGPL-3.0: fine for running it inside their own business; tell them to read the licence before they sell it or offer it to others.

## 2. Connect the cameras
Ask: how many cameras, which brand of recorder or camera, and what each one looks at.
- They need the RTSP link of each camera. Look up the link pattern in the maker's own manual for their exact brand and model. Do not guess. Some cloud-only or battery cameras have no RTSP: say so.
- Suggest a **view-only** camera user, and the smaller "sub stream", which is lighter on the computer.
- **Never ask for the camera password in chat.** Copy `cameras.example.json` to `~/camera-monitor/cameras.json`, fill in the names, and let the user type user name, password and address into the file themselves. Do not open or print that file after that. To change it, edit single fields by script without printing the links. Special characters in a password must be URL-encoded.
- Only cameras they own or are allowed to use. Never open a camera port to the internet.
- `python S/app.py test` says which cameras connect. It never prints a link.

No camera yet? A video file path works as a `source`, so they can try it first.

## 3. Say what to count
- `python S/app.py names` lists what it sees on every camera now. Put the matching names in `count`.
- The normal model (`yolo11s.pt`) knows people, cars, trucks, buses, motorcycles, bicycles, cats, dogs, bags, bottles, chairs and similar everyday things.
- For parcels, helmets and other things, set `"model": "yoloe-11s-seg-pf.pt"` and `"sure": 0.25` on that camera, then run `names` again. Its words can be odd ("storage box", "carton"): list every name it uses for the thing.
- `zone` counts only inside an area: points from 0 to 1, `[[0,0.3],[1,0.3],[1,1],[0,1]]`. Things count when their bottom centre is inside.
- A forklift is usually counted as `truck` by the normal model. `safety vest` and `helmet` need the second model. One camera uses one model.
- **Empty shelf spots:** set `spots` instead of `count`: boxes from 0 to 1, `[[left, top, right, bottom], ...]`, one for each place that must stay full. The number shown is how many look empty (dark, plain, no colour). Look at a still picture with the user, mark the spots together, then test each one full and empty. If it is wrong, change `dark` (62), `plain` (7) or `part` (0.35). It works on a fixed camera with a dark shelf back. On bright or white shelf backs it often does not, so say so.
- `"size": 960` helps with small or far things and is slower.
- Then run it, open the page together, and compare the count with what they can see. Fix `sure`, `zone` or `size` until it is close. Tell them it can still miscount.

## 4. Set the rules
Each camera can have one `alert`: `more_than`, `for_seconds` (how long before it counts), `say` (`{n}` becomes the number) and optional `between`: `["22:00","06:00"]`. `quiet_seconds` is the wait before the same camera may alert again. A camera that goes dark for `offline_seconds` (60) also sends an alert.

**Alerts on the phone** are optional and send words and numbers only, never a picture. The simple free way is the ntfy app: pick a long random topic name, subscribe to it in the app, and put `https://ntfy.sh/<topic>` in `phone`. Explain that anyone who knows the topic name can read the messages, so it must be long and random and `say` must hold nothing private. Ask before turning it on.

**Queue next to sales:** the monitor saves one line a minute in `counts.csv`. If the user gives you a sales report by hour, put the average people count beside the receipts for each hour, and show where the queue grows and sales do not. The camera counts people, not customers who left, so do not claim lost sales as a number.

## 5. Run it
`python S/app.py run`, then open http://localhost:8790. Only that computer can open the page. Offer to start it when the computer starts, and set that up only if they say yes. The computer must stay on and awake.

## Rules that stay
- Heads are blurred on the page. Do not remove that, and do not add face recognition, names, or tracking of a named person.
- Alerts are about counts and things, not about judging a person. The user looks and decides.
- Not for toilets, changing rooms, bedrooms or anywhere people expect privacy.
- Remind them to put up a camera notice, tell staff, and follow their local privacy law (in Malaysia, the PDPA).
- It is a helper, not a security, fire or safety system. Never promise it catches everything.
