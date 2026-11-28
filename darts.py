start = 501
total_scored = 0
turns = 0
import copy
import tkinter as tk
from tkinter import font, messagebox

CHECKOUTS = {
    170: "Fishy? T20 T20 Bull", 167: "T20 T19 Bull", 164: "T20 T18 Bull",
    161: "T20 T17 Bull", 160: "T20 T20 D20", 158: "T20 T20 D19",
    157: "T20 T19 D20", 156: "T20 T20 D18", 155: "T20 T19 D19",
    154: "T20 T18 D20", 153: "T20 T19 D18", 152: "T20 T20 D16",
    151: "T20 T17 D20", 150: "T20 T18 D18", 149: "T20 T19 D16",
    148: "T20 T16 D20", 147: "T20 T17 D18", 146: "T20 T18 D16",
    145: "T20 T15 D20", 144: "T20 T20 D12", 143: "T20 T17 D16",
    142: "T20 T14 D20", 141: "T20 T19 D12", 140: "T20 T20 D10",
    139: "T19 T14 D20", 138: "T20 T18 D12", 137: "T20 T19 D10",
    136: "T20 T20 D8",  135: "T20 T17 D12", 134: "T20 T14 D16",
    133: "T20 T19 D8",  132: "Bull Bull D16", 131: "T20 T13 D16",
    130: "T20 T20 D5",  129: "T19 T16 D12", 128: "T18 T14 D16",
    127: "T20 T17 D8",  126: "T19 T19 D6",  125: "25 T20 D20",
    124: "T20 T16 D8",  123: "T19 T16 D9",  122: "T18 T18 D7",
    121: "T20 T11 D14", 120: "T20 20 D20",  119: "T19 T12 D13",
    118: "T20 18 D20",  117: "T20 17 D20",  116: "T20 16 D20",
    115: "T20 15 D20",  114: "T20 14 D20",  113: "T20 13 D20",
    112: "T20 12 D20",  111: "T20 19 D16",  110: "T20 10 D20",
    109: "T20 9 D20",   108: "T20 16 D16",  107: "T19 10 D20",
    106: "T20 6 D20",   105: "T20 13 D16",  104: "T18 10 D20",
    103: "T19 6 D20",   102: "T20 10 D16",  101: "T20 9 D16",
    100: "T20 D20",     99: "T19 10 D16",   98: "T20 D19",
    97: "T19 D20",      96: "T20 D18",      95: "T19 D19",
    94: "T18 D20",      93: "T19 D18",      92: "T20 D16",
    91: "T17 D20",      90: "T20 D15",      89: "T19 D16",
    88: "T20 D14",      87: "T17 D18",      86: "T18 D16",
    85: "T15 D20",      84: "T20 D12",      83: "T17 D16",
    82: "Bull D16",     81: "T19 D12",      80: "T20 D10",
    79: "T13 D20",      78: "T18 D12",      77: "T19 D10",
    76: "T20 D8",       75: "T17 D12",      74: "T14 D16",
    73: "T19 D8",       72: "T16 D12",      71: "T13 D16",
    70: "T10 D20",      69: "T19 D6",       68: "T20 D4",
    67: "T17 D8",       66: "T10 D18",      65: "25 D20",
    64: "T16 D8",       63: "T13 D12",      62: "T10 D16",
    61: "25 D18",       60: "20 D20",       59: "19 D20",
    58: "18 D20",       57: "17 D20",       56: "16 D20",
    55: "15 D20",       54: "14 D20",       53: "13 D20",
    52: "12 D20",       51: "19 D16",       50: "Bull",
    49: "9 D20",        48: "16 D16",       47: "15 D16",
    46: "6 D20",        45: "13 D16",       44: "12 D16",
    43: "11 D16",       42: "10 D16",       41: "9 D16",
    40: "D20",          39: "7 D16",        38: "D19",
    37: "5 D16",        36: "D18",          35: "3 D16",
    34: "D17",          33: "1 D16",        32: "D16",
    31: "15 D8",        30: "D15",          29: "13 D8",
    28: "D14",          27: "11 D8",        26: "D13",
    25: "9 D8",         24: "D12",          23: "7 D8",
    22: "D11",          21: "5 D8",         20: "D10",
    19: "3 D8",         18: "D9",           17: "1 D8",
    16: "D8",           15: "7 D4",         14: "D7",
    13: "5 D4",         12: "D6",           11: "3 D4",
    10: "D5",           9: "1 D4",          8: "D4",
    7: "3 D2",          6: "D3",            5: "1 D2",
    4: "D2",            3: "1 D1",          2: "D1"
}

IMPOSSIBLE_SCORES = {163, 166, 169, 172, 173, 175, 176, 178, 179}
NINE_DART_OUTS = {141, 144, 167, 170}
MAX_LEGS_PER_SET = 18


def pick_best_font(root):
    available = {f.lower(): f for f in font.families(root)}
    for candidate in ("overpass", "segoe ui", "arial", "helvetica"):
        if candidate in available:
            return available[candidate]
    return "TkDefaultFont"


def is_still_on_nine_darter(player):
    """Return True if the player has started a leg and can still finish in 3 visits (9 darts)."""
    leg_turns = player["leg_turns"]
    rem = player["remaining"]

    if rem <= 0 or leg_turns == 0:
        return False
    if leg_turns == 1:
        return rem == 321 or rem in NINE_DART_OUTS
    if leg_turns == 2:
        return rem <= 170 and rem in CHECKOUTS
    return False


class DartsScorerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("501 Darts Scorer")
        self.root.geometry("980x640")
        self.root.configure(bg="#09111e")
        self.font_family = pick_best_font(self.root)

        self.players = []
        self.history = []
        self.max_sets = 7
        self.sets_to_win = 4
        self.legs_to_win_set = 3
        self.current_set = 1
        self.current_leg = 1
        self.leg_starter_index = 0
        self.turn_index = 0
        self.match_over = False

        self.build_setup_screen()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def build_setup_screen(self):
        self.clear_window()

        top_bar = tk.Frame(self.root, bg="#0d264c", height=54)
        top_bar.pack(fill="x")
        tk.Label(
            top_bar, text="DARTS", font=(self.font_family, 14, "bold"),
            bg="#c8102e", fg="white", padx=14, pady=6
        ).pack(side="left", padx=(20, 0), pady=10)
        tk.Label(
            top_bar, text="WORLD CHAMPIONSHIP 501", font=(self.font_family, 15, "bold"),
            bg="#0d264c", fg="#f8fafc", padx=14, pady=6
        ).pack(side="left", pady=10)

        frame = tk.Frame(self.root, bg="#09111e", padx=30, pady=25)
        frame.pack(expand=True, fill="both")

        tk.Label(
            frame, text="MATCH CONFIGURATION", font=(self.font_family, 16, "bold"),
            bg="#09111e", fg="#facc15"
        ).pack(pady=(0, 18))

        sets_frame = tk.Frame(frame, bg="#09111e")
        sets_frame.pack(pady=8)
        tk.Label(
            sets_frame, text="Max Sets (1–7):",
            font=(self.font_family, 12), bg="#09111e", fg="#e2e8f0"
        ).pack(side="left", padx=(0, 10))
        self.sets_var = tk.IntVar(value=self.max_sets)
        tk.Spinbox(
            sets_frame, from_=1, to=7, textvariable=self.sets_var,
            width=5, font=(self.font_family, 12, "bold"), justify="center"
        ).pack(side="left")

        legs_frame = tk.Frame(frame, bg="#09111e")
        legs_frame.pack(pady=8)
        tk.Label(
            legs_frame, text=f"Legs to Win Set (1–{MAX_LEGS_PER_SET}):",
            font=(self.font_family, 12), bg="#09111e", fg="#e2e8f0"
        ).pack(side="left", padx=(0, 10))
        self.legs_var = tk.IntVar(value=self.legs_to_win_set)
        tk.Spinbox(
            legs_frame, from_=1, to=MAX_LEGS_PER_SET, textvariable=self.legs_var,
            width=5, font=(self.font_family, 12, "bold"), justify="center"
        ).pack(side="left")

        players_count_frame = tk.Frame(frame, bg="#09111e")
        players_count_frame.pack(pady=8)
        tk.Label(
            players_count_frame, text="Number of Players (2–4):",
            font=(self.font_family, 12), bg="#09111e", fg="#e2e8f0"
        ).pack(side="left", padx=(0, 10))
        self.num_players_var = tk.IntVar(value=2)
        tk.Spinbox(
            players_count_frame, from_=2, to=4, textvariable=self.num_players_var,
            width=5, font=(self.font_family, 12, "bold"), justify="center",
            command=self.update_name_fields
        ).pack(side="left")

        self.names_container = tk.Frame(frame, bg="#09111e")
        self.names_container.pack(pady=15)
        self.name_entries = []
        self.update_name_fields()

        tk.Button(
            frame, text="START MATCH", font=(self.font_family, 13, "bold"),
            bg="#c8102e", fg="white", activebackground="#991b1b",
            padx=24, pady=8, relief="flat", cursor="hand2",
            command=self.start_match
        ).pack(pady=15)

    def update_name_fields(self):
        for widget in self.names_container.winfo_children():
            widget.destroy()
        self.name_entries.clear()

        try:
            count = int(self.num_players_var.get())
        except ValueError:
            count = 2
        count = max(2, min(4, count))

        for i in range(count):
            row = tk.Frame(self.names_container, bg="#09111e")
            row.pack(pady=4)
            tk.Label(
                row, text=f"Player {i + 1} Name:", width=14, anchor="e",
                font=(self.font_family, 11), bg="#09111e", fg="#cbd5e1"
            ).pack(side="left", padx=(0, 8))
            entry = tk.Entry(row, font=(self.font_family, 11), width=22)
            entry.insert(0, f"Player {i + 1}")
            entry.pack(side="left")
            self.name_entries.append(entry)

    def start_match(self):
        try:
            self.max_sets = int(self.sets_var.get())
            if not (1 <= self.max_sets <= 7):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Sets", "Please choose between 1 and 7 sets.")
            return

        try:
            self.legs_to_win_set = int(self.legs_var.get())
            if not (1 <= self.legs_to_win_set <= MAX_LEGS_PER_SET):
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Legs",
                f"Please choose between 1 and {MAX_LEGS_PER_SET} legs to win a set."
            )
            return

        self.sets_to_win = (self.max_sets // 2) + 1
        self.current_set = 1
        self.current_leg = 1
        self.leg_starter_index = 0
        self.turn_index = 0
        self.match_over = False
        self.history = []

        self.players = []
        for idx, entry in enumerate(self.name_entries):
            name = entry.get().strip().upper() or f"PLAYER {idx + 1}"
            self.players.append({
                "name": name,
                "remaining": 501,
                "legs": 0,
                "sets": 0,
                "total_scored": 0,
                "turns": 0,
                "leg_turns": 0,
                "180s": 0,
                "nine_darters": 0,
                "breaks": 0,
                "ton_plus_finishes": []
            })

        self.build_game_screen()

    def save_snapshot(self):
        self.history.append({
            "players": copy.deepcopy(self.players),
            "current_set": self.current_set,
            "current_leg": self.current_leg,
            "leg_starter_index": self.leg_starter_index,
            "turn_index": self.turn_index,
            "match_over": self.match_over,
            "status_text": self.status_label.cget("text"),
            "status_fg": self.status_label.cget("fg")
        })
        self.undo_btn.config(state="normal")

    def undo_last_turn(self):
        if not self.history:
            return

        snap = self.history.pop()
        self.players = snap["players"]
        self.current_set = snap["current_set"]
        self.current_leg = snap["current_leg"]
        self.leg_starter_index = snap["leg_starter_index"]
        self.turn_index = snap["turn_index"]
        self.match_over = snap["match_over"]

        self.score_entry.config(state="normal")
        self.submit_btn.config(state="normal")
        self.status_label.config(text=f"UNDONE LAST TURN  |  {snap['status_text']}", fg="#fbbf24")
        self.undo_btn.config(state="normal" if self.history else "disabled")

        self.refresh_ui()
        self.score_entry.focus_set()

    def build_game_screen(self):
        self.clear_window()

        top_bar = tk.Frame(self.root, bg="#0d264c")
        top_bar.pack(fill="x")

        tk.Label(
            top_bar, text="DARTS", font=(self.font_family, 13, "bold"),
            bg="#c8102e", fg="white", padx=12, pady=6
        ).pack(side="left", padx=(18, 0), pady=8)

        self.header_label = tk.Label(
            top_bar, text="", font=(self.font_family, 13, "bold"),
            bg="#0d264c", fg="#f8fafc", padx=14, pady=6
        )
        self.header_label.pack(side="left", pady=8)

        tk.Label(
            top_bar, text="501", font=(self.font_family, 14, "bold"),
            bg="#1e3a8a", fg="#facc15", padx=14, pady=6
        ).pack(side="right", padx=18, pady=8)

        board_outer = tk.Frame(self.root, bg="#1e3a8a", padx=3, pady=3)
        board_outer.pack(fill="x", padx=22, pady=(14, 8))

        board_frame = tk.Frame(board_outer, bg="#0f172a")
        board_frame.pack(fill="x")

        headers = ["PLAYER", "SETS", "LEGS", "TO GO", "180s", "AVG", "9-DART", "CHECKOUT"]
        widths = [20, 6, 6, 8, 6, 8, 12, 18]
        header_bgs = ["#16243d", "#8b0000", "#1e3a8a", "#0b1324", "#16243d", "#16243d", "#16243d", "#16243d"]

        for col, (text, w, hbg) in enumerate(zip(headers, widths, header_bgs)):
            tk.Label(
                board_frame, text=text, width=w, font=(self.font_family, 10, "bold"),
                bg=hbg, fg="#cbd5e1", pady=6, borderwidth=1, relief="solid"
            ).grid(row=0, column=col, sticky="nsew")

        self.row_widgets = []
        for r, p in enumerate(self.players, start=1):
            row_dict = {}
            keys = ["name_cell", "sets", "legs", "remaining", "180s", "avg", "nine_dart", "route"]
            for col, (key, w) in enumerate(zip(keys, widths)):
                if key == "name_cell":
                    cell = tk.Frame(
                        board_frame, bg="#182641",
                        borderwidth=1, relief="solid"
                    )
                    cell.grid(row=r, column=col, sticky="nsew")
                    prefix_lbl = tk.Label(
                        cell, text="   ", font=(self.font_family, 12, "bold"),
                        bg="#182641", fg="#ffffff", pady=9
                    )
                    prefix_lbl.pack(side="left", padx=(6, 0))

                    name_lbl = tk.Label(
                        cell, text="", font=(self.font_family, 12, "bold"),
                        bg="#182641", fg="#ffffff", pady=9
                    )
                    name_lbl.pack(side="left")

                    gold_nine_lbl = tk.Label(
                        cell, text="", font=(self.font_family, 13, "bold"),
                        bg="#182641", fg="#facc15", pady=9
                    )
                    gold_nine_lbl.pack(side="left", padx=(6, 0))

                    row_dict["name_cell"] = cell
                    row_dict["prefix"] = prefix_lbl
                    row_dict["name"] = name_lbl
                    row_dict["gold_nine"] = gold_nine_lbl
                else:
                    font_size = 15 if key == "remaining" else 12
                    weight = "bold" if key in ("sets", "legs", "remaining", "nine_dart") else "normal"
                    lbl = tk.Label(
                        board_frame, text="", width=w,
                        font=(self.font_family, font_size, weight),
                        bg="#182641", fg="#f8fafc", pady=9,
                        borderwidth=1, relief="solid"
                    )
                    lbl.grid(row=r, column=col, sticky="nsew")
                    row_dict[key] = lbl
            self.row_widgets.append(row_dict)

        input_frame = tk.Frame(self.root, bg="#09111e", pady=12)
        input_frame.pack()

        self.turn_label = tk.Label(
            input_frame, text="", font=(self.font_family, 14, "bold"),
            bg="#09111e", fg="#facc15"
        )
        self.turn_label.pack(pady=(0, 8))

        entry_row = tk.Frame(input_frame, bg="#09111e")
        entry_row.pack()

        tk.Label(
            entry_row, text="ENTER SCORE:", font=(self.font_family, 12, "bold"),
            bg="#09111e", fg="#e2e8f0"
        ).pack(side="left", padx=(0, 10))

        self.score_entry = tk.Entry(
            entry_row, font=(self.font_family, 16, "bold"), width=7, justify="center",
            bg="#f8fafc", fg="#0f172a"
        )
        self.score_entry.pack(side="left", padx=(0, 10))
        self.score_entry.bind("<Return>", lambda event: self.submit_score())

        self.submit_btn = tk.Button(
            entry_row, text="SUBMIT", font=(self.font_family, 12, "bold"),
            bg="#c8102e", fg="white", activebackground="#991b1b",
            padx=16, pady=4, relief="flat", cursor="hand2",
            command=self.submit_score
        )
        self.submit_btn.pack(side="left", padx=(0, 8))

        self.undo_btn = tk.Button(
            entry_row, text="UNDO", font=(self.font_family, 12, "bold"),
            bg="#334155", fg="white", activebackground="#1e293b",
            padx=14, pady=4, relief="flat", cursor="hand2",
            state="disabled", command=self.undo_last_turn
        )
        self.undo_btn.pack(side="left")

        self.status_label = tk.Label(
            self.root, text="GAME ON! Enter a 3-dart score (0–180).",
            font=(self.font_family, 12, "bold"), bg="#16243d", fg="#38bdf8",
            padx=20, pady=7
        )
        self.status_label.pack(fill="x", padx=22, pady=4)

        ton_box = tk.Frame(self.root, bg="#0f172a", padx=14, pady=8, borderwidth=1, relief="solid")
        ton_box.pack(fill="x", padx=22, pady=(4, 6))

        tk.Label(
            ton_box, text="TON+ FINISHES (100+ CHECKOUTS)",
            font=(self.font_family, 10, "bold"), bg="#0f172a", fg="#facc15"
        ).pack(anchor="w", pady=(0, 4))

        self.ton_labels = []
        for _ in self.players:
            lbl = tk.Label(
                ton_box, text="", font=(self.font_family, 10),
                bg="#0f172a", fg="#e2e8f0", anchor="w"
            )
            lbl.pack(fill="x", pady=1)
            self.ton_labels.append(lbl)

        tk.Button(
            self.root, text="New Match Setup", font=(self.font_family, 10),
            bg="#334155", fg="white", relief="flat", padx=12, pady=4,
            cursor="hand2", command=self.build_setup_screen
        ).pack(side="bottom", pady=10)

        self.refresh_ui()
        self.score_entry.focus_set()

    def show_170_screen(self, player_name):
        popup = tk.Toplevel(self.root)
        popup.title("170 CHECKOUT!")
        popup.geometry("540x300")
        popup.configure(bg="#0b162c")
        popup.transient(self.root)
        popup.grab_set()

        banner = tk.Frame(popup, bg="#c8102e", pady=8)
        banner.pack(fill="x")
        tk.Label(
            banner, text="DARTS  |  MAXIMUM CHECKOUT",
            font=(self.font_family, 12, "bold"), bg="#c8102e", fg="white"
        ).pack()

        tk.Label(
            popup, text="170", font=(self.font_family, 64, "bold"),
            bg="#0b162c", fg="#facc15"
        ).pack(pady=(12, 0))

        tk.Label(
            popup, text="THE BIG FISH!  (T20 • T20 • BULL)",
            font=(self.font_family, 14, "bold"), bg="#0b162c", fg="#38bdf8"
        ).pack(pady=4)

        tk.Label(
            popup, text=f"CHECKED OUT BY {player_name}",
            font=(self.font_family, 13, "bold"), bg="#0b162c", fg="#f8fafc"
        ).pack(pady=6)

        tk.Button(
            popup, text="CONTINUE MATCH", font=(self.font_family, 11, "bold"),
            bg="#16a34a", fg="white", padx=18, pady=6, relief="flat",
            cursor="hand2", command=popup.destroy
        ).pack(pady=12)

        popup.bind("<Return>", lambda e: popup.destroy())
        popup.focus_set()
        self.root.wait_window(popup)

    def show_break_of_throw_screen(self, winner_name, starter_name, broke_throw, leg_num, set_num):
        popup = tk.Toplevel(self.root)
        popup.title("THROW STATUS")
        popup.geometry("560x310")
        popup.configure(bg="#0b162c")
        popup.transient(self.root)
        popup.grab_set()

        header_bg = "#c8102e" if broke_throw else "#1e3a8a"
        header_txt = (
            f"DARTS  |  SET {set_num} LEG {leg_num} — BREAK OF THROW"
            if broke_throw
            else f"DARTS  |  SET {set_num} LEG {leg_num} — THROW HELD"
        )
        banner = tk.Frame(popup, bg=header_bg, pady=8)
        banner.pack(fill="x")
        tk.Label(
            banner, text=header_txt,
            font=(self.font_family, 11, "bold"), bg=header_bg, fg="white"
        ).pack()

        headline = "BREAK OF THROW!" if broke_throw else "THROW HELD"
        headline_color = "#facc15" if broke_throw else "#38bdf8"
        tk.Label(
            popup, text=headline, font=(self.font_family, 38, "bold"),
            bg="#0b162c", fg=headline_color
        ).pack(pady=(22, 6))

        detail = (
            f"{winner_name} BROKE {starter_name}'S THROW!"
            if broke_throw
            else f"{winner_name} HELD THROW (STARTED THE LEG)."
        )
        tk.Label(
            popup, text=detail, font=(self.font_family, 13, "bold"),
            bg="#0b162c", fg="#f8fafc"
        ).pack(pady=6)

        tk.Button(
            popup, text="CONTINUE", font=(self.font_family, 11, "bold"),
            bg="#16a34a", fg="white", padx=18, pady=6, relief="flat",
            cursor="hand2", command=popup.destroy
        ).pack(pady=16)

        popup.bind("<Return>", lambda e: popup.destroy())
        popup.focus_set()
        self.root.wait_window(popup)

    def prepare_next_leg(self, won_set=False):
        if won_set:
            self.current_set += 1
            self.current_leg = 1
            for p in self.players:
                p["legs"] = 0
                p["remaining"] = 501
                p["leg_turns"] = 0
            self.leg_starter_index = (self.leg_starter_index + 1) % len(self.players)
        else:
            self.current_leg += 1
            for p in self.players:
                p["remaining"] = 501
                p["leg_turns"] = 0
            self.leg_starter_index = (self.leg_starter_index + 1) % len(self.players)

        self.turn_index = self.leg_starter_index

    def refresh_ui(self):
        starter_name = self.players[self.leg_starter_index]["name"]
        self.header_label.config(
            text=f"SET {self.current_set} OF {self.max_sets} (FIRST TO {self.sets_to_win})   •   "
                 f"LEG {self.current_leg} (FIRST TO {self.legs_to_win_set})   •   "
                 f"THROW: {starter_name}"
        )

        for idx, p in enumerate(self.players):
            avg = (p["total_scored"] / p["turns"]) if p["turns"] > 0 else 0.0
            if p["remaining"] in CHECKOUTS:
                route = CHECKOUTS[p["remaining"]]
            elif p["remaining"] <= 169:
                route = "NO OUT"
            else:
                route = "-"

            is_active = (idx == self.turn_index) and not self.match_over
            row_bg = "#253b63" if is_active else "#182641"
            prefix_text = "▶" if is_active else " "
            on_nine_now = (not self.match_over) and is_still_on_nine_darter(p)

            if on_nine_now:
                nine_text = "⚡ ON A 9!"
                nine_fg = "#facc15"
            elif p["nine_darters"] > 0:
                nine_text = f"★ {p['nine_darters']}x 9-DART"
                nine_fg = "#facc15"
            else:
                nine_text = "-"
                nine_fg = "#64748b"

            w = self.row_widgets[idx]
            w["name_cell"].config(bg=row_bg)
            w["prefix"].config(text=prefix_text, bg=row_bg, fg="#38bdf8" if is_active else "#cbd5e1")
            w["name"].config(text=p["name"], bg=row_bg, fg="#ffffff" if is_active else "#cbd5e1")
            w["gold_nine"].config(text="9" if on_nine_now else "", bg=row_bg, fg="#facc15")
            w["sets"].config(text=str(p["sets"]), bg="#991b1b", fg="white")
            w["legs"].config(text=str(p["legs"]), bg="#1d4ed8", fg="white")
            w["remaining"].config(text=str(p["remaining"]), bg="#09111e", fg="#facc15")
            w["180s"].config(text=str(p["180s"]), bg=row_bg, fg="#38bdf8" if p["180s"] > 0 else "#94a3b8")
            w["avg"].config(text=f"{avg:.2f}", bg=row_bg, fg="#f8fafc")
            w["nine_dart"].config(text=nine_text, bg=row_bg, fg=nine_fg)
            w["route"].config(
                text=route, bg=row_bg,
                fg="#4ade80" if p["remaining"] in CHECKOUTS else "#94a3b8"
            )

            ton_list = p["ton_plus_finishes"]
            ton_summary = ", ".join(ton_list) if ton_list else "None"
            self.ton_labels[idx].config(text=f"{p['name']}: {ton_summary}")

        if not self.match_over:
            active_player = self.players[self.turn_index]
            self.turn_label.config(text=f"THROWING: {active_player['name']}")

    def submit_score(self):
        if self.match_over:
            return

        raw = self.score_entry.get().strip()
        self.score_entry.delete(0, tk.END)

        try:
            score = int(raw)
        except ValueError:
            self.status_label.config(text="INVALID INPUT! Enter a whole number (0–180).", fg="#f87171")
            return

        if score < 0 or score > 180 or score in IMPOSSIBLE_SCORES:
            self.status_label.config(text=f"{score} IS NOT A VALID 3-DART SCORE!", fg="#f87171")
            return

        self.save_snapshot()

        winner_idx = self.turn_index
        player = self.players[winner_idx]
        player["turns"] += 1
        player["leg_turns"] += 1
        newscore = player["remaining"] - score

        if newscore < 0 or newscore == 1:
            self.status_label.config(
                text=f"BUST! {player['name']} REMAINS ON {player['remaining']}.", fg="#f87171"
            )
            self.turn_index = (self.turn_index + 1) % len(self.players)
        elif newscore == 0:
            checkout_val = player["remaining"]
            route_used = CHECKOUTS.get(checkout_val, "")
            is_170_checkout = (checkout_val == 170)
            is_nine_darter = (player["leg_turns"] == 3)
            broke_throw = (winner_idx != self.leg_starter_index)
            starter_name = self.players[self.leg_starter_index]["name"]
            finished_set = self.current_set
            finished_leg = self.current_leg

            player["remaining"] = 0
            player["total_scored"] += score
            player["legs"] += 1
            if checkout_val >= 100:
                entry_str = f"{checkout_val} ({route_used})" if route_used else str(checkout_val)
                player["ton_plus_finishes"].append(entry_str)
            if is_nine_darter:
                player["nine_darters"] += 1
            if broke_throw:
                player["breaks"] += 1

            if is_170_checkout:
                self.show_170_screen(player["name"])

            self.show_break_of_throw_screen(
                player["name"], starter_name, broke_throw, finished_leg, finished_set
            )

            nine_banner = " ★ 9-DART FINISH! ★" if is_nine_darter else ""
            break_banner = " [BREAK OF THROW]" if broke_throw else " [THROW HELD]"

            if player["legs"] >= self.legs_to_win_set:
                player["sets"] += 1
                if player["sets"] >= self.sets_to_win or self.current_set == self.max_sets:
                    self.match_over = True
                    self.refresh_ui()
                    self.turn_label.config(text=f"🏆 MATCH WINNER: {player['name']}!", fg="#4ade80")
                    self.status_label.config(
                        text=f"GAME SHOT AND THE MATCH TO {player['name']}!{break_banner}{nine_banner}",
                        fg="#4ade80"
                    )
                    self.score_entry.config(state="disabled")
                    self.submit_btn.config(state="disabled")
                    return
                else:
                    self.prepare_next_leg(won_set=True)
                    self.status_label.config(
                        text=f"GAME SHOT AND THE SET TO {player['name']}!{break_banner}{nine_banner} Starting Set {self.current_set}.",
                        fg="#4ade80"
                    )
            else:
                self.prepare_next_leg(won_set=False)
                self.status_label.config(
                    text=f"GAME SHOT AND THE LEG TO {player['name']}!{break_banner}{nine_banner} Starting Leg {self.current_leg}.",
                    fg="#4ade80"
                )
        else:
            player["remaining"] = newscore
            player["total_scored"] += score
            if score == 180:
                player["180s"] += 1
                self.status_label.config(
                    text=f"ONE HUNDRED AND EIGHTY!! {player['name']} hits maximum # {player['180s']} ({newscore} left).",
                    fg="#facc15"
                )
            elif newscore in CHECKOUTS:
                self.status_label.config(
                    text=f"{player['name']} ON A FINISH: {CHECKOUTS[newscore]}", fg="#38bdf8"
                )
            elif newscore <= 169:
                self.status_label.config(
                    text=f"{player['name']} LEFT ON {newscore} (BOGEY NUMBER).", fg="#fbbf24"
                )
            else:
                self.status_label.config(
                    text=f"{player['name']} SCORED {score} ({newscore} REMAINING).", fg="#e2e8f0"
                )
            self.turn_index = (self.turn_index + 1) % len(self.players)

        self.refresh_ui()
        self.score_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = DartsScorerApp(root)
    root.mainloop()
