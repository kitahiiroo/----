# -*- coding: utf-8 -*-
"""A small Tkinter chord practice app."""

from __future__ import annotations

import random
import time
import tkinter as tk
from dataclasses import dataclass
from tkinter import font as tkfont, ttk


@dataclass(frozen=True)
class ChordType:
    key: str
    category: str
    suffix: str
    short_cn: str
    full_cn: str
    english: str
    is_plain_major: bool = False

    def primary_name(self, root: str) -> str:
        if self.is_plain_major:
            return f"{root}和弦"
        return f"{root}{self.short_cn}和弦"

    def full_name(self, root: str) -> str:
        return f"{root}{self.full_cn}"

    def english_name(self, root: str) -> str:
        return f"{root} {self.english}"

    def symbol_name(self, root: str) -> str:
        return f"{root}{self.suffix}"


@dataclass(frozen=True)
class FingerDot:
    string: int
    fret: int
    finger: str


@dataclass(frozen=True)
class Barre:
    fret: int
    from_string: int
    to_string: int
    finger: str


@dataclass(frozen=True)
class GuitarShape:
    title: str
    muted: tuple[int, ...]
    dots: tuple[FingerDot, ...]
    barres: tuple[Barre, ...]
    roots: tuple[tuple[int, int], ...]
    frets: int = 4


ROOTS = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
NATURAL_ROOTS = {"C", "D", "E", "F", "G", "A", "B"}

CHORD_TYPES = [
    ChordType("major", "triad", "", "大三", "大三和弦", "major", True),
    ChordType("minor", "triad", "m", "小三", "小三和弦", "minor"),
    ChordType("diminished", "triad", "dim", "减三", "减三和弦", "diminished"),
    ChordType("augmented", "triad", "aug", "增三", "增三和弦", "augmented"),
    ChordType("dominant7", "seventh", "7", "属七", "属七和弦", "dominant seventh"),
    ChordType("major7", "seventh", "maj7", "大七", "大七和弦", "major seventh"),
    ChordType("minor7", "seventh", "m7", "小七", "小七和弦", "minor seventh"),
    ChordType("minor_major7", "seventh", "mMaj7", "小大七", "小大七和弦", "minor major seventh"),
    ChordType("half_diminished7", "seventh", "m7b5", "半减七", "半减七和弦", "half-diminished seventh"),
    ChordType("diminished7", "seventh", "dim7", "减七", "减七和弦", "diminished seventh"),
]

CATEGORY_LABELS = {
    "triad": "三和弦",
    "seventh": "七和弦",
}

GUITAR_SHAPES = {
    "major": GuitarShape(
        "6弦根音 E 形封闭",
        (),
        (FingerDot(5, 3, "3"), FingerDot(4, 3, "4"), FingerDot(3, 2, "2")),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (4, 3), (1, 1)),
    ),
    "minor": GuitarShape(
        "6弦根音 Em 形封闭",
        (),
        (FingerDot(5, 3, "3"), FingerDot(4, 3, "4")),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (4, 3), (1, 1)),
    ),
    "diminished": GuitarShape(
        "6弦根音减三封闭",
        (2, 1),
        (FingerDot(5, 2, "2"), FingerDot(4, 3, "4")),
        (Barre(1, 6, 3, "1"),),
        ((6, 1), (4, 3)),
    ),
    "augmented": GuitarShape(
        "6弦根音增三封闭",
        (),
        (FingerDot(5, 4, "4"), FingerDot(4, 3, "3")),
        (Barre(1, 6, 1, "1"), Barre(2, 3, 2, "2")),
        ((6, 1), (4, 3), (1, 1)),
    ),
    "dominant7": GuitarShape(
        "6弦根音属七封闭",
        (),
        (FingerDot(5, 3, "3"), FingerDot(3, 2, "2")),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (1, 1)),
    ),
    "major7": GuitarShape(
        "6弦根音大七封闭",
        (),
        (FingerDot(5, 3, "4"), FingerDot(4, 2, "2"), FingerDot(3, 2, "3")),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (1, 1)),
    ),
    "minor7": GuitarShape(
        "6弦根音小七封闭",
        (),
        (FingerDot(5, 3, "3"),),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (1, 1)),
    ),
    "minor_major7": GuitarShape(
        "6弦根音小大七封闭",
        (),
        (FingerDot(5, 3, "3"), FingerDot(4, 2, "2")),
        (Barre(1, 6, 1, "1"),),
        ((6, 1), (1, 1)),
    ),
    "half_diminished7": GuitarShape(
        "6弦根音半减七封闭",
        (2, 1),
        (FingerDot(5, 2, "2"),),
        (Barre(1, 6, 3, "1"),),
        ((6, 1),),
    ),
    "diminished7": GuitarShape(
        "6弦根音减七封闭",
        (1,),
        (FingerDot(5, 2, "2"), FingerDot(4, 3, "4"), FingerDot(2, 3, "3")),
        (Barre(1, 6, 3, "1"),),
        ((6, 1), (4, 3)),
    ),
}

GUITAR_SHAPES_5TH_ROOT = {
    "major": GuitarShape(
        "5弦根音 A 形封闭",
        (6,),
        (FingerDot(4, 3, "3"), FingerDot(3, 3, "3"), FingerDot(2, 3, "3")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1), (3, 3)),
    ),
    "minor": GuitarShape(
        "5弦根音 Am 形封闭",
        (6,),
        (FingerDot(4, 3, "3"), FingerDot(3, 3, "4"), FingerDot(2, 2, "2")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1), (3, 3)),
    ),
    "diminished": GuitarShape(
        "5弦根音减三封闭",
        (6, 1),
        (FingerDot(4, 2, "2"), FingerDot(3, 3, "4"), FingerDot(2, 2, "3")),
        (Barre(1, 5, 5, "1"),),
        ((5, 1), (3, 3)),
    ),
    "augmented": GuitarShape(
        "5弦根音增三封闭",
        (6, 1),
        (FingerDot(4, 4, "4"), FingerDot(3, 3, "2"), FingerDot(2, 3, "3")),
        (Barre(1, 5, 5, "1"),),
        ((5, 1), (3, 3)),
    ),
    "dominant7": GuitarShape(
        "5弦根音属七封闭",
        (6,),
        (FingerDot(4, 3, "3"), FingerDot(2, 3, "4")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1),),
    ),
    "major7": GuitarShape(
        "5弦根音大七封闭",
        (6,),
        (FingerDot(4, 3, "3"), FingerDot(3, 2, "2"), FingerDot(2, 3, "4")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1),),
    ),
    "minor7": GuitarShape(
        "5弦根音小七封闭",
        (6,),
        (FingerDot(4, 3, "3"), FingerDot(2, 2, "2")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1),),
    ),
    "minor_major7": GuitarShape(
        "5弦根音小大七封闭",
        (6,),
        (FingerDot(4, 3, "4"), FingerDot(3, 2, "2"), FingerDot(2, 2, "3")),
        (Barre(1, 5, 1, "1"),),
        ((5, 1),),
    ),
    "half_diminished7": GuitarShape(
        "5弦根音半减七封闭",
        (6, 1),
        (FingerDot(4, 2, "2"), FingerDot(2, 2, "3")),
        (Barre(1, 5, 2, "1"),),
        ((5, 1),),
    ),
    "diminished7": GuitarShape(
        "5弦根音减七封闭",
        (6, 1),
        (FingerDot(4, 2, "2"), FingerDot(3, 3, "4"), FingerDot(2, 2, "3")),
        (Barre(1, 5, 5, "1"),),
        ((5, 1),),
    ),
}

GUITAR_SHAPE_SETS = {
    "sixth": GUITAR_SHAPES,
    "fifth": GUITAR_SHAPES_5TH_ROOT,
}

APP_BG = "#ffffff"
SETTINGS_BG = "#f6f7f9"
SURFACE = "#ffffff"
INK = "#111111"
MUTED = "#6b7280"
LINE = "#e5e7eb"
SOFT_LINE = "#f0f2f5"
ERROR = "#b42318"

ACCENT_COLORS = [
    "#111111",
    "#1f2937",
    "#334155",
    "#0f766e",
    "#2563eb",
]


class ChordTrainerApp:
    def __init__(self, master: tk.Tk) -> None:
        self.master = master
        self.master.title("和弦练习器")
        self.master.geometry("1040x700")
        self.master.minsize(900, 640)

        self.running = False
        self.current_pool: list[tuple[str, ChordType]] = []
        self.last_chord: tuple[str, str] | None = None
        self.next_change_at = 0.0
        self.interval_seconds = 4.0
        self.tick_job: str | None = None
        self.settings_window: tk.Toplevel | None = None
        self.interval_preview: ttk.Label | None = None
        self.current_chord_type: ChordType | None = None
        self.current_shape: GuitarShape | None = None
        self.current_chord_symbol = "Ready"
        self.guitar_panel_x: int | None = None
        self.guitar_panel_y: int | None = None
        self.guitar_panel_width = 190
        self.guitar_panel_height = 220
        self.drag_start: tuple[int, int, int, int] | None = None
        self.resize_start: tuple[int, int, int, int] | None = None
        self.toggle_press: tuple[int, int] | None = None

        self.mode_var = tk.StringVar(value="seconds")
        self.seconds_var = tk.DoubleVar(value=4.0)
        self.bpm_var = tk.IntVar(value=90)
        self.time_signature_var = tk.StringVar(value="4/4")
        self.change_count_var = tk.DoubleVar(value=1.0)
        self.change_unit_var = tk.StringVar(value="小节")
        self.always_on_top_var = tk.BooleanVar(value=False)
        self.no_repeat_var = tk.BooleanVar(value=True)
        self.show_guitar_shape_var = tk.BooleanVar(value=True)
        self.root_position_var = tk.StringVar(value="sixth")
        self.root_position_buttons: dict[str, tk.Label] = {}

        self.root_vars = {root: tk.BooleanVar(value=True) for root in ROOTS}
        self.category_vars = {
            "triad": tk.BooleanVar(value=True),
            "seventh": tk.BooleanVar(value=True),
        }
        self.type_vars = {chord.key: tk.BooleanVar(value=True) for chord in CHORD_TYPES}
        for var in (self.seconds_var, self.bpm_var, self.time_signature_var, self.change_count_var, self.change_unit_var):
            var.trace_add("write", lambda *_: self._update_interval_preview())
        self.root_position_var.trace_add("write", lambda *_: self._refresh_guitar_shape())

        self._configure_style()
        self._build_ui()
        self._bind_shortcuts()
        self._apply_always_on_top()
        self._update_interval_preview()

    def _configure_style(self) -> None:
        self.master.configure(bg=APP_BG)
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background=APP_BG)
        style.configure("Surface.TFrame", background=SURFACE)
        style.configure("Settings.TFrame", background=SETTINGS_BG)
        style.configure("SettingsSurface.TFrame", background=SURFACE)
        style.configure("TLabel", background=APP_BG, foreground=INK)
        style.configure("Panel.TLabel", background=SURFACE, foreground=INK)
        style.configure("Title.TLabel", background=APP_BG, foreground=INK, font=("Microsoft YaHei UI", 18, "bold"))
        style.configure("SettingsTitle.TLabel", background=SETTINGS_BG, foreground=INK, font=("Microsoft YaHei UI", 18, "bold"))
        style.configure("Kicker.TLabel", background=APP_BG, foreground=MUTED, font=("Microsoft YaHei UI", 10))
        style.configure("SettingsKicker.TLabel", background=SETTINGS_BG, foreground=MUTED, font=("Microsoft YaHei UI", 10))
        style.configure("Meta.TLabel", background=SURFACE, foreground=MUTED, font=("Microsoft YaHei UI", 12))
        style.configure("Small.TLabel", background=SURFACE, foreground=MUTED, font=("Microsoft YaHei UI", 10))
        style.configure("Error.TLabel", background=SURFACE, foreground=ERROR, font=("Microsoft YaHei UI", 11))
        style.configure(
            "TButton",
            background="#ffffff",
            foreground=INK,
            font=("Microsoft YaHei UI", 11),
            padding=(14, 9),
            bordercolor=LINE,
            borderwidth=1,
        )
        style.configure(
            "Primary.TButton",
            background=INK,
            foreground="#ffffff",
            font=("Microsoft YaHei UI", 12, "bold"),
            padding=(18, 10),
            borderwidth=0,
        )
        style.configure("TCheckbutton", background=SURFACE, foreground=INK, font=("Microsoft YaHei UI", 10))
        style.configure("TRadiobutton", background=SURFACE, foreground=INK, font=("Microsoft YaHei UI", 10))
        style.configure("TSpinbox", fieldbackground="#ffffff", background=SURFACE, foreground=INK)
        style.configure("TCombobox", fieldbackground="#ffffff", background=SURFACE, foreground=INK)
        style.configure(
            "TLabelframe",
            background=SURFACE,
            foreground=INK,
            bordercolor=SOFT_LINE,
            lightcolor=SOFT_LINE,
            darkcolor=SOFT_LINE,
            relief="solid",
        )
        style.configure("TLabelframe.Label", background=SURFACE, foreground=INK, font=("Microsoft YaHei UI", 11, "bold"))
        style.configure("Horizontal.TProgressbar", troughcolor="#f3f4f6", background="#111111", thickness=8)
        style.configure("Vertical.TScrollbar", background="#d1d5db", troughcolor=SETTINGS_BG, bordercolor=SETTINGS_BG, arrowcolor=MUTED)
        style.map("TButton", background=[("active", "#f3f4f6")])
        style.map("Primary.TButton", background=[("active", "#333333")], foreground=[("active", "#ffffff")])

    def _build_ui(self) -> None:
        shell = ttk.Frame(self.master, padding=22)
        shell.pack(fill=tk.BOTH, expand=True)
        shell.columnconfigure(0, weight=1)
        shell.rowconfigure(0, weight=1)

        self._build_display(shell)

    def _build_display(self, parent: ttk.Frame) -> None:
        wrapper = tk.Frame(parent, bg=SURFACE, highlightthickness=1, highlightbackground=LINE)
        wrapper.grid(row=0, column=0, sticky="nsew")
        wrapper.columnconfigure(0, weight=1)
        wrapper.rowconfigure(1, weight=1)

        self.display_panel = tk.Frame(wrapper, bg=SURFACE)
        self.display_panel.grid(row=0, column=0, rowspan=3, sticky="nsew")
        self.display_panel.columnconfigure(0, weight=1)
        self.display_panel.rowconfigure(1, weight=1)

        header = tk.Frame(self.display_panel, bg=SURFACE)
        header.grid(row=0, column=0, sticky="ew", padx=28, pady=(22, 0))
        header.columnconfigure(0, weight=1)

        title_area = tk.Frame(header, bg=SURFACE)
        title_area.grid(row=0, column=0, sticky="w")

        tk.Label(
            title_area,
            text="Chord Trainer",
            bg=SURFACE,
            fg=INK,
            font=("Segoe UI Variable Display", 18, "bold"),
        ).grid(row=0, column=0, sticky="w")

        self.state_label = tk.Label(
            title_area,
            text="READY",
            bg="#f3f4f6",
            fg=MUTED,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=4,
        )
        self.state_label.grid(row=0, column=1, sticky="w", padx=(12, 0))

        tk.Label(
            title_area,
            text="简称为主，中文批注辅助",
            bg=SURFACE,
            fg=MUTED,
            font=("Microsoft YaHei UI", 10),
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(4, 0))

        header_actions = tk.Frame(header, bg=SURFACE)
        header_actions.grid(row=0, column=1, sticky="e")

        self.interval_label = tk.Label(
            header_actions,
            text="",
            bg=SURFACE,
            fg=MUTED,
            font=("Microsoft YaHei UI", 11),
        )
        self.interval_label.grid(row=0, column=0, sticky="e")

        ttk.Button(header_actions, text="设置", command=self._open_settings).grid(row=0, column=1, sticky="e", padx=(12, 0))

        center = tk.Frame(self.display_panel, bg=SURFACE)
        center.grid(row=1, column=0, sticky="nsew", padx=28, pady=(12, 8))
        center.columnconfigure(0, weight=1)
        center.rowconfigure(0, weight=1)
        center.rowconfigure(1, weight=8)
        center.rowconfigure(2, weight=1)

        tk.Label(
            center,
            text="CHORD",
            bg=SURFACE,
            fg=MUTED,
            font=("Segoe UI", 10, "bold"),
        ).grid(row=0, column=0, sticky="s")

        self.chord_label = tk.Label(
            center,
            text="Ready",
            anchor="center",
            justify="center",
            bg=SURFACE,
            fg=INK,
            font=("Segoe UI Variable Display", 118, "bold"),
            wraplength=780,
        )
        self.chord_label.grid(row=1, column=0, sticky="nsew", pady=(4, 0))
        center.bind("<Configure>", lambda _event: (self._fit_chord_text(), self._place_guitar_panel()))

        self.full_label = tk.Label(
            center,
            text="中文批注将在这里显示",
            anchor="center",
            justify="center",
            bg=SURFACE,
            fg=MUTED,
            font=("Microsoft YaHei UI", 17),
            wraplength=760,
        )
        self.full_label.grid(row=2, column=0, sticky="n", pady=(0, 4))

        self.guitar_panel = tk.Frame(center, bg=SURFACE, highlightthickness=1, highlightbackground=SOFT_LINE, cursor="fleur")
        self.guitar_panel.columnconfigure(0, weight=1)
        self.guitar_panel.rowconfigure(0, weight=1)

        self.guitar_content = tk.Frame(self.guitar_panel, bg=SURFACE)
        self.guitar_content.grid(row=0, column=0, sticky="nsew")
        self.guitar_content.columnconfigure(0, weight=1)
        self.guitar_content.rowconfigure(2, weight=1)

        root_position_row = tk.Frame(self.guitar_content, bg=SURFACE)
        root_position_row.grid(row=0, column=0, sticky="w", padx=8, pady=(8, 0))
        for key, text in (("sixth", "6弦"), ("fifth", "5弦")):
            button = tk.Label(
                root_position_row,
                text=text,
                bg="#f3f4f6",
                fg=MUTED,
                font=("Microsoft YaHei UI", 8, "bold"),
                padx=7,
                pady=2,
                cursor="hand2",
            )
            button.pack(side=tk.LEFT, padx=(0, 5))
            button.bind("<Button-1>", lambda _event, value=key: self._set_root_position(value))
            self.root_position_buttons[key] = button

        self.shape_title_label = tk.Label(
            self.guitar_content,
            text="指法结构 -",
            bg=SURFACE,
            fg=MUTED,
            font=("Microsoft YaHei UI", 8, "bold"),
        )
        self.shape_title_label.grid(row=1, column=0, sticky="w", padx=8, pady=(6, 0))

        self.shape_toggle_button = tk.Canvas(
            self.guitar_panel,
            width=18,
            height=18,
            bg=SURFACE,
            highlightthickness=0,
            borderwidth=0,
            cursor="hand2",
        )
        self.shape_toggle_button.place(relx=1, x=-7, y=7, anchor="ne")
        self.shape_toggle_button.bind("<ButtonPress-1>", self._start_shape_toggle)
        self.shape_toggle_button.bind("<B1-Motion>", self._drag_guitar_panel)
        self.shape_toggle_button.bind("<ButtonRelease-1>", self._release_shape_toggle)

        self.shape_canvas = tk.Canvas(
            self.guitar_content,
            bg=SURFACE,
            highlightthickness=0,
            borderwidth=0,
        )
        self.shape_canvas.grid(row=2, column=0, sticky="nsew", padx=8, pady=(0, 10))
        self.shape_canvas.bind("<Configure>", lambda _event: self._draw_guitar_shape(self.current_shape))

        self.resize_handle = tk.Canvas(
            self.guitar_panel,
            width=16,
            height=16,
            bg=SURFACE,
            highlightthickness=0,
            borderwidth=0,
            cursor="sizing",
        )
        self.resize_handle.place(relx=1, rely=1, x=-2, y=-2, anchor="se")
        self._draw_resize_handle()
        self.resize_handle.bind("<ButtonPress-1>", self._start_guitar_panel_resize)
        self.resize_handle.bind("<B1-Motion>", self._resize_guitar_panel)
        self.resize_handle.bind("<ButtonRelease-1>", lambda _event: setattr(self, "resize_start", None))

        self._sync_root_position_buttons()
        self._draw_shape_toggle_button()
        self._bind_guitar_panel_drag()
        self.master.after_idle(self._place_guitar_panel)

        meta = tk.Frame(self.display_panel, bg=SURFACE)
        meta.grid(row=2, column=0, sticky="ew", padx=28, pady=(0, 14))
        meta.columnconfigure(0, weight=1)
        meta.columnconfigure(1, weight=1)
        meta.columnconfigure(2, weight=1)

        detail_bg = "#f9fafb"
        detail_fg = "#374151"
        detail_font = ("Microsoft YaHei UI", 11, "bold")
        self.root_label = tk.Label(meta, text="Root -", bg=detail_bg, fg=detail_fg, font=detail_font, padx=12, pady=12)
        self.root_label.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.symbol_label = tk.Label(meta, text="English -", bg=detail_bg, fg=detail_fg, font=detail_font, padx=12, pady=12)
        self.symbol_label.grid(row=0, column=1, sticky="ew", padx=4)
        self.english_label = tk.Label(meta, text="Group -", bg=detail_bg, fg=detail_fg, font=detail_font, padx=12, pady=12)
        self.english_label.grid(row=0, column=2, sticky="ew", padx=(8, 0))

        footer = tk.Frame(self.display_panel, bg=SURFACE)
        footer.grid(row=3, column=0, sticky="ew", padx=28, pady=(0, 24))
        footer.columnconfigure(0, weight=1)

        self.progress = ttk.Progressbar(footer, orient=tk.HORIZONTAL, mode="determinate", maximum=100)
        self.progress.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        self.countdown_label = tk.Label(
            footer,
            text="下一次: -",
            anchor="center",
            bg=SURFACE,
            fg=MUTED,
            font=("Microsoft YaHei UI", 11),
        )
        self.countdown_label.grid(row=1, column=0, sticky="ew")

        self.error_label = tk.Label(
            footer,
            text="",
            anchor="center",
            bg=SURFACE,
            fg=ERROR,
            font=("Microsoft YaHei UI", 11),
        )
        self.error_label.grid(row=2, column=0, sticky="ew", pady=(8, 0))

        buttons = ttk.Frame(footer, style="Surface.TFrame")
        buttons.grid(row=3, column=0, sticky="ew", pady=(16, 0))
        buttons.columnconfigure(0, weight=1)
        buttons.columnconfigure(1, weight=1)
        buttons.columnconfigure(2, weight=1)

        self.start_button = ttk.Button(buttons, text="开始", style="Primary.TButton", command=self.toggle_running)
        self.start_button.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        ttk.Button(buttons, text="换一个", command=self.show_next_chord).grid(row=0, column=1, sticky="ew", padx=4)
        ttk.Button(buttons, text="重置", command=self.reset_display).grid(row=0, column=2, sticky="ew", padx=(8, 0))

    def _place_guitar_panel(self) -> None:
        if not hasattr(self, "guitar_panel"):
            return

        width, height = self._guitar_panel_size()
        parent_width = max(self.guitar_panel.master.winfo_width(), width + 24)
        parent_height = max(self.guitar_panel.master.winfo_height(), height + 24)
        if self.show_guitar_shape_var.get():
            width = min(width, max(150, parent_width - 16))
            height = min(height, max(150, parent_height - 16))
            self.guitar_panel_width = width
            self.guitar_panel_height = height

        if self.guitar_panel_x is None or self.guitar_panel_y is None:
            x = parent_width - width - 12
            y = 12
        else:
            x = self.guitar_panel_x
            y = self.guitar_panel_y

        x = max(8, min(x, parent_width - width - 8))
        y = max(8, min(y, parent_height - height - 8))
        self.guitar_panel_x = x
        self.guitar_panel_y = y
        self.guitar_panel.place(x=x, y=y, width=width, height=height)

    def _guitar_panel_size(self) -> tuple[int, int]:
        if self.show_guitar_shape_var.get():
            return self.guitar_panel_width, self.guitar_panel_height
        return 28, 28

    def _draw_resize_handle(self) -> None:
        if not hasattr(self, "resize_handle"):
            return
        self.resize_handle.delete("all")
        for offset in (4, 8, 12):
            self.resize_handle.create_line(
                16 - offset,
                15,
                15,
                16 - offset,
                fill="#c5cad3",
                width=1,
            )

    def _draw_shape_toggle_button(self) -> None:
        if not hasattr(self, "shape_toggle_button"):
            return
        visible = self.show_guitar_shape_var.get()
        self.shape_toggle_button.delete("all")
        self.shape_toggle_button.create_oval(2, 2, 16, 16, fill="#f3f4f6", outline=LINE)
        self.shape_toggle_button.create_text(
            9,
            8,
            text="–" if visible else "+",
            fill=MUTED,
            font=("Segoe UI", 9, "bold"),
        )

    def _toggle_guitar_shape_visible(self) -> None:
        self._set_guitar_shape_visible(not self.show_guitar_shape_var.get())

    def _start_shape_toggle(self, event: tk.Event) -> None:
        self.toggle_press = (event.x_root, event.y_root)
        self._start_guitar_panel_drag(event)

    def _release_shape_toggle(self, event: tk.Event) -> None:
        if self.toggle_press is None:
            return
        start_x, start_y = self.toggle_press
        self.toggle_press = None
        moved = abs(event.x_root - start_x) + abs(event.y_root - start_y)
        if moved <= 4:
            self._toggle_guitar_shape_visible()

    def _set_guitar_shape_visible(self, visible: bool) -> None:
        self.show_guitar_shape_var.set(visible)
        if not hasattr(self, "guitar_panel"):
            return
        if visible:
            self.guitar_content.grid()
            self.resize_handle.place(relx=1, rely=1, x=-2, y=-2, anchor="se")
            self._refresh_guitar_shape()
        else:
            self.guitar_content.grid_remove()
            self.resize_handle.place_forget()
        self._draw_shape_toggle_button()
        self._place_guitar_panel()

    def _set_root_position(self, value: str) -> None:
        self.root_position_var.set(value)
        self._refresh_guitar_shape()

    def _sync_root_position_buttons(self) -> None:
        selected = self.root_position_var.get()
        for key, button in self.root_position_buttons.items():
            if key == selected:
                button.configure(bg=INK, fg="#ffffff")
            else:
                button.configure(bg="#f3f4f6", fg=MUTED)

    def _bind_guitar_panel_drag(self) -> None:
        draggable_widgets = (
            self.guitar_panel,
            self.guitar_content,
            self.shape_title_label,
            self.shape_canvas,
        )
        for widget in draggable_widgets:
            widget.bind("<ButtonPress-1>", self._start_guitar_panel_drag)
            widget.bind("<B1-Motion>", self._drag_guitar_panel)

    def _start_guitar_panel_drag(self, event: tk.Event) -> None:
        self.drag_start = (event.x_root, event.y_root, self.guitar_panel.winfo_x(), self.guitar_panel.winfo_y())

    def _drag_guitar_panel(self, event: tk.Event) -> None:
        if self.drag_start is None:
            return
        start_x, start_y, panel_x, panel_y = self.drag_start
        self.guitar_panel_x = panel_x + event.x_root - start_x
        self.guitar_panel_y = panel_y + event.y_root - start_y
        self._place_guitar_panel()

    def _start_guitar_panel_resize(self, event: tk.Event) -> None:
        self.resize_start = (event.x_root, event.y_root, self.guitar_panel_width, self.guitar_panel_height)

    def _resize_guitar_panel(self, event: tk.Event) -> None:
        if self.resize_start is None:
            return

        start_x, start_y, start_width, start_height = self.resize_start
        parent_width = max(self.guitar_panel.master.winfo_width(), 180)
        parent_height = max(self.guitar_panel.master.winfo_height(), 180)
        min_width = 150
        min_height = 150
        max_width = max(min_width, parent_width - self.guitar_panel.winfo_x() - 8)
        max_height = max(min_height, parent_height - self.guitar_panel.winfo_y() - 8)

        self.guitar_panel_width = max(min_width, min(max_width, start_width + event.x_root - start_x))
        self.guitar_panel_height = max(min_height, min(max_height, start_height + event.y_root - start_y))
        self._place_guitar_panel()
        self._draw_guitar_shape(self.current_shape)

    def _selected_guitar_shape(self, chord: ChordType | None) -> GuitarShape | None:
        if chord is None:
            return None
        shape_set = GUITAR_SHAPE_SETS.get(self.root_position_var.get(), GUITAR_SHAPES)
        return shape_set.get(chord.key)

    def _refresh_guitar_shape(self) -> None:
        if not hasattr(self, "shape_canvas"):
            return
        shape = self._selected_guitar_shape(self.current_chord_type)
        self.current_shape = shape
        self._sync_root_position_buttons()
        self.shape_title_label.configure(text=shape.title if shape else "指法结构 -")
        self._draw_guitar_shape(shape)
        if self.show_guitar_shape_var.get():
            self._place_guitar_panel()

    def _draw_guitar_shape(self, shape: GuitarShape | None) -> None:
        canvas = self.shape_canvas
        canvas.delete("all")

        width = canvas.winfo_width()
        height = canvas.winfo_height()
        if width <= 1:
            width = max(self.guitar_panel_width - 16, 134)
        if height <= 1:
            height = max(self.guitar_panel_height - 82, 78)
        if shape is None:
            canvas.create_text(
                width / 2,
                height / 2,
                text="指法结构 -",
                fill=MUTED,
                font=("Segoe UI", max(8, min(12, int(height * 0.12)))),
            )
            return

        strings = (6, 5, 4, 3, 2, 1)
        label_space = max(24, min(42, int(width * 0.16)))
        left = label_space
        right_edge = max(left + 60, width - 8)
        top = max(18, min(30, int(height * 0.18)))
        bottom = max(10, min(20, int(height * 0.12)))
        chart_width = right_edge - left
        chart_height = max(46, height - top - bottom)
        size_scale = max(0.75, min(1.7, min(chart_width / 176, chart_height / 78)))
        string_gap = chart_width / 5
        fret_gap = chart_height / shape.frets
        string_font = max(6, int(7 * size_scale))
        fret_font = max(6, int(7 * size_scale))
        dot_font = max(6, int(7 * size_scale))
        dot_radius = max(5, int(7 * size_scale))
        barre_width = max(10, int(13 * size_scale))
        root_radius = max(5, int(6 * size_scale))

        def x_for(string: int) -> float:
            return left + (6 - string) * string_gap

        def y_for_fret_line(fret_index: int) -> float:
            return top + fret_index * fret_gap

        def y_for_note(fret: int) -> float:
            return top + (fret - 0.5) * fret_gap

        for i in range(shape.frets + 1):
            y = y_for_fret_line(i)
            canvas.create_line(left, y, right_edge, y, fill=LINE, width=2 if i == 0 else 1)

        for string in strings:
            x = x_for(string)
            canvas.create_line(x, top, x, top + chart_height, fill="#cfd4dc", width=2 if string in (6, 5) else 1)
            label = "x" if string in shape.muted else str(string)
            canvas.create_text(x, top - max(8, int(9 * size_scale)), text=label, fill=MUTED, font=("Segoe UI", string_font, "bold"))

        for fret in range(1, shape.frets + 1):
            text = "R品" if fret == 1 else f"+{fret - 1}"
            canvas.create_text(left - max(16, int(20 * size_scale)), y_for_note(fret), text=text, fill=MUTED, font=("Microsoft YaHei UI", fret_font))

        for barre in shape.barres:
            x1 = x_for(barre.from_string)
            x2 = x_for(barre.to_string)
            y = y_for_note(barre.fret)
            canvas.create_line(min(x1, x2), y, max(x1, x2), y, fill=INK, width=barre_width, capstyle=tk.ROUND)
            canvas.create_text((x1 + x2) / 2, y, text=barre.finger, fill="#ffffff", font=("Segoe UI", dot_font, "bold"))

        for dot in shape.dots:
            x = x_for(dot.string)
            y = y_for_note(dot.fret)
            canvas.create_oval(x - dot_radius, y - dot_radius, x + dot_radius, y + dot_radius, fill=INK, outline=INK)
            canvas.create_text(x, y, text=dot.finger, fill="#ffffff", font=("Segoe UI", dot_font, "bold"))

        root_color = "#2563eb"
        for string, fret in shape.roots:
            x = x_for(string)
            y = y_for_note(fret)
            dx = -root_radius - 3 if string == 1 else root_radius + 3
            badge_x = x + dx
            badge_y = y - root_radius - 3
            canvas.create_oval(
                badge_x - root_radius,
                badge_y - root_radius,
                badge_x + root_radius,
                badge_y + root_radius,
                fill=SURFACE,
                outline=root_color,
                width=2,
            )
            canvas.create_text(badge_x, badge_y, text="R", fill=root_color, font=("Segoe UI", max(5, root_radius), "bold"))

    def _fit_chord_text(self) -> None:
        if not hasattr(self, "chord_label"):
            return

        text = self.current_chord_symbol or self.chord_label.cget("text")
        available_width = max(self.chord_label.winfo_width() - 56, 260)
        available_height = max(self.chord_label.winfo_height() - 20, 90)
        family = "Segoe UI Variable Display"
        size = 132
        min_size = 58

        while size > min_size:
            test_font = tkfont.Font(family=family, size=size, weight="bold")
            if test_font.measure(text) <= available_width and test_font.metrics("linespace") <= available_height:
                break
            size -= 4

        self.chord_label.configure(font=(family, size, "bold"))

    def _make_section(self, parent: ttk.Frame, title: str, row: int) -> ttk.Frame:
        section = tk.Frame(parent, bg=SURFACE, highlightthickness=1, highlightbackground=SOFT_LINE)
        section.grid(row=row, column=0, sticky="ew", pady=(0, 12))
        section.columnconfigure(0, weight=1)

        ttk.Label(
            section,
            text=title,
            style="Panel.TLabel",
            font=("Microsoft YaHei UI", 11, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=14, pady=(12, 8))

        content = ttk.Frame(section, style="Surface.TFrame", padding=(14, 0, 14, 14))
        content.grid(row=1, column=0, sticky="ew")
        content.columnconfigure(0, weight=1)
        return content

    def _build_controls(self, parent: ttk.Frame) -> None:
        title = ttk.Label(parent, text="练习设置", style="SettingsTitle.TLabel")
        title.grid(row=0, column=0, sticky="w")

        subtitle = ttk.Label(parent, text="筛选和弦、设置节奏，然后开始随机提示", style="SettingsKicker.TLabel")
        subtitle.grid(row=1, column=0, sticky="w", pady=(2, 14))

        timing = self._make_section(parent, "变换间隔", 2)
        timing.columnconfigure(1, weight=1)

        ttk.Radiobutton(
            timing,
            text="按秒数",
            value="seconds",
            variable=self.mode_var,
            command=self._update_interval_preview,
        ).grid(row=0, column=0, sticky="w")
        seconds_spin = ttk.Spinbox(
            timing,
            from_=0.5,
            to=600,
            increment=0.5,
            textvariable=self.seconds_var,
            width=8,
            command=self._update_interval_preview,
        )
        seconds_spin.grid(row=0, column=1, sticky="w", padx=(8, 4))
        ttk.Label(timing, text="秒", style="Panel.TLabel").grid(row=0, column=2, sticky="w")

        ttk.Radiobutton(
            timing,
            text="按 BPM",
            value="bpm",
            variable=self.mode_var,
            command=self._update_interval_preview,
        ).grid(row=1, column=0, sticky="w", pady=(10, 0))

        bpm_row = ttk.Frame(timing, style="Surface.TFrame")
        bpm_row.grid(row=1, column=1, columnspan=2, sticky="ew", padx=(8, 0), pady=(10, 0))
        bpm_row.columnconfigure(5, weight=1)
        ttk.Label(bpm_row, text="BPM", style="Panel.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(
            bpm_row,
            from_=20,
            to=300,
            increment=1,
            textvariable=self.bpm_var,
            width=6,
            command=self._update_interval_preview,
        ).grid(row=0, column=1, sticky="w", padx=(6, 12))
        ttk.Label(bpm_row, text="拍号", style="Panel.TLabel").grid(row=0, column=2, sticky="w")
        signature_box = ttk.Combobox(
            bpm_row,
            textvariable=self.time_signature_var,
            values=("4/4", "3/4", "2/4", "6/8", "8/3", "12/8"),
            width=6,
        )
        signature_box.grid(row=0, column=3, sticky="w", padx=(6, 12))
        ttk.Label(bpm_row, text="每", style="Panel.TLabel").grid(row=0, column=4, sticky="w")
        ttk.Spinbox(
            bpm_row,
            from_=0.25,
            to=64,
            increment=0.25,
            textvariable=self.change_count_var,
            width=7,
            command=self._update_interval_preview,
        ).grid(row=0, column=5, sticky="w", padx=(6, 6))
        ttk.Combobox(
            bpm_row,
            textvariable=self.change_unit_var,
            values=("小节", "拍"),
            width=5,
            state="readonly",
        ).grid(row=0, column=6, sticky="w")

        self.interval_preview = ttk.Label(timing, text="", style="Small.TLabel")
        self.interval_preview.grid(row=2, column=0, columnspan=3, sticky="w", pady=(10, 0))

        options = self._make_section(parent, "播放选项", 3)
        options.columnconfigure(0, weight=1)
        ttk.Checkbutton(
            options,
            text="窗口置顶",
            variable=self.always_on_top_var,
            command=self._apply_always_on_top,
        ).grid(row=0, column=0, sticky="w")
        ttk.Checkbutton(options, text="避免连续重复", variable=self.no_repeat_var).grid(row=0, column=1, sticky="w", padx=(10, 0))

        guitar = self._make_section(parent, "指法提示", 4)
        guitar.columnconfigure(1, weight=1)
        ttk.Checkbutton(
            guitar,
            text="显示指法提示",
            variable=self.show_guitar_shape_var,
            command=lambda: self._set_guitar_shape_visible(self.show_guitar_shape_var.get()),
        ).grid(row=0, column=0, sticky="w")

        roots = self._make_section(parent, "根音", 5)
        for i, root in enumerate(ROOTS):
            ttk.Checkbutton(
                roots,
                text=root,
                variable=self.root_vars[root],
                command=self._ensure_running_pool,
            ).grid(row=i // 6, column=i % 6, sticky="w", padx=(0, 8), pady=2)

        root_buttons = ttk.Frame(roots, style="Surface.TFrame")
        root_buttons.grid(row=2, column=0, columnspan=6, sticky="ew", pady=(8, 0))
        ttk.Button(root_buttons, text="全选", command=lambda: self._set_roots("all")).pack(side=tk.LEFT)
        ttk.Button(root_buttons, text="自然音", command=lambda: self._set_roots("natural")).pack(side=tk.LEFT, padx=(8, 0))
        ttk.Button(root_buttons, text="清空", command=lambda: self._set_roots("none")).pack(side=tk.LEFT, padx=(8, 0))

        types = self._make_section(parent, "和弦类型", 6)
        parent.rowconfigure(6, weight=1)
        types.columnconfigure(0, weight=1)
        types.columnconfigure(1, weight=1)

        type_buttons = ttk.Frame(types, style="Surface.TFrame")
        type_buttons.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        ttk.Button(type_buttons, text="全选", command=lambda: self._set_chord_types("all")).pack(side=tk.LEFT)
        ttk.Button(type_buttons, text="清空", command=lambda: self._set_chord_types("none")).pack(side=tk.LEFT, padx=(8, 0))

        triad_frame = ttk.Frame(types, style="Surface.TFrame")
        triad_frame.grid(row=1, column=0, sticky="nw", padx=(0, 12))
        seventh_frame = ttk.Frame(types, style="Surface.TFrame")
        seventh_frame.grid(row=1, column=1, sticky="nw")

        self._build_type_group(triad_frame, "triad")
        self._build_type_group(seventh_frame, "seventh")

    def _open_settings(self) -> None:
        if self.settings_window is not None:
            try:
                if self.settings_window.winfo_exists():
                    self.settings_window.lift()
                    self.settings_window.focus_set()
                    return
            except tk.TclError:
                self.settings_window = None

        settings = tk.Toplevel(self.master)
        self.settings_window = settings
        settings.title("练习设置")
        settings.geometry("560x640")
        settings.minsize(500, 460)
        settings.configure(bg=SETTINGS_BG)
        settings.transient(self.master)
        settings.columnconfigure(0, weight=1)
        settings.rowconfigure(0, weight=1)
        settings.rowconfigure(1, weight=0)
        settings.protocol("WM_DELETE_WINDOW", self._close_settings)

        body = ttk.Frame(settings, style="Settings.TFrame", padding=(18, 18, 10, 0))
        body.grid(row=0, column=0, sticky="nsew")
        body.columnconfigure(0, weight=1)
        body.rowconfigure(0, weight=1)

        canvas = tk.Canvas(body, bg=SETTINGS_BG, highlightthickness=0, borderwidth=0)
        scrollbar = ttk.Scrollbar(body, orient=tk.VERTICAL, command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns", padx=(10, 0))

        content = ttk.Frame(canvas, style="Settings.TFrame", padding=(0, 0, 8, 18))
        content.columnconfigure(0, weight=1)
        content_window = canvas.create_window((0, 0), window=content, anchor="nw")

        def update_scroll_region(_event: tk.Event) -> None:
            canvas.configure(scrollregion=canvas.bbox("all"))

        def resize_content(event: tk.Event) -> None:
            canvas.itemconfigure(content_window, width=event.width)

        def scroll_with_wheel(event: tk.Event) -> None:
            canvas.yview_scroll(int(-event.delta / 120), "units")

        content.bind("<Configure>", update_scroll_region)
        canvas.bind("<Configure>", resize_content)
        settings.bind("<MouseWheel>", scroll_with_wheel)
        settings.bind("<Button-4>", lambda _event: canvas.yview_scroll(-3, "units"))
        settings.bind("<Button-5>", lambda _event: canvas.yview_scroll(3, "units"))

        self._build_controls(content)

        footer = ttk.Frame(settings, style="Settings.TFrame", padding=(18, 12, 18, 18))
        footer.grid(row=1, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)
        ttk.Button(footer, text="完成", style="Primary.TButton", command=self._close_settings).grid(row=0, column=0, sticky="ew")

        self._update_interval_preview()

    def _close_settings(self) -> None:
        if self.settings_window is None:
            return

        settings = self.settings_window
        self.settings_window = None
        self.interval_preview = None
        try:
            settings.destroy()
        except tk.TclError:
            pass

    def _build_type_group(self, parent: ttk.Frame, category: str) -> None:
        ttk.Checkbutton(
            parent,
            text=CATEGORY_LABELS[category],
            variable=self.category_vars[category],
            command=self._ensure_running_pool,
        ).grid(row=0, column=0, sticky="w", pady=(0, 6))

        row = 1
        for chord in CHORD_TYPES:
            if chord.category != category:
                continue
            ttk.Checkbutton(
                parent,
                text=chord.full_cn.replace("和弦", ""),
                variable=self.type_vars[chord.key],
                command=self._ensure_running_pool,
            ).grid(row=row, column=0, sticky="w", pady=2)
            row += 1

    def _bind_shortcuts(self) -> None:
        self.master.bind("<space>", lambda _event: self.show_next_chord())
        self.master.bind("<Return>", lambda _event: self.toggle_running())
        self.master.protocol("WM_DELETE_WINDOW", self._on_close)

    def _apply_always_on_top(self) -> None:
        self.master.attributes("-topmost", bool(self.always_on_top_var.get()))

    def _set_roots(self, mode: str) -> None:
        for root, var in self.root_vars.items():
            if mode == "all":
                var.set(True)
            elif mode == "natural":
                var.set(root in NATURAL_ROOTS)
            else:
                var.set(False)
        self._ensure_running_pool()

    def _set_chord_types(self, mode: str) -> None:
        selected = mode == "all"
        for var in self.category_vars.values():
            var.set(selected)
        for var in self.type_vars.values():
            var.set(selected)
        self._ensure_running_pool()

    def _selected_roots(self) -> list[str]:
        return [root for root, var in self.root_vars.items() if var.get()]

    def _selected_chord_types(self) -> list[ChordType]:
        selected = []
        for chord in CHORD_TYPES:
            if self.category_vars[chord.category].get() and self.type_vars[chord.key].get():
                selected.append(chord)
        return selected

    def _build_pool(self) -> list[tuple[str, ChordType]]:
        roots = self._selected_roots()
        chord_types = self._selected_chord_types()
        return [(root, chord) for root in roots for chord in chord_types]

    def _ensure_running_pool(self) -> None:
        self.error_label.configure(text="")
        if not self.running:
            return
        pool = self._build_pool()
        if pool:
            self.current_pool = pool
            return
        self.stop("至少选择一个根音和一种和弦类型")

    def _parse_positive_float(self, value: object, field_name: str, minimum: float = 0.0) -> float:
        try:
            result = float(value) # type: ignore
        except (TypeError, ValueError):
            raise ValueError(f"{field_name}必须是数字") from None
        if result <= minimum:
            raise ValueError(f"{field_name}必须大于 {minimum:g}")
        return result

    def _parse_time_signature(self, raw_value: str) -> tuple[int, int]:
        text = raw_value.strip().replace("／", "/").replace("\\", "/")
        if "/" in text:
            upper_text, lower_text = text.split("/", 1)
        elif text.isdigit() and len(text) == 2:
            upper_text, lower_text = text[0], text[1]
        else:
            raise ValueError("拍号格式应为 4/4、3/4、6/8，也可以输入 44")

        try:
            numerator = int(upper_text)
            denominator = int(lower_text)
        except ValueError:
            raise ValueError("拍号上下数字必须是整数") from None

        if numerator <= 0 or denominator <= 0:
            raise ValueError("拍号上下数字必须大于 0")
        return numerator, denominator

    def _calculate_interval(self) -> float:
        if self.mode_var.get() == "seconds":
            return self._parse_positive_float(self.seconds_var.get(), "秒数", 0)

        bpm = self._parse_positive_float(self.bpm_var.get(), "BPM", 0)
        count = self._parse_positive_float(self.change_count_var.get(), "变换单位", 0)
        numerator, denominator = self._parse_time_signature(self.time_signature_var.get())

        quarter_note_seconds = 60.0 / bpm
        signature_beat_seconds = quarter_note_seconds * 4.0 / denominator
        if self.change_unit_var.get() == "小节":
            return count * numerator * signature_beat_seconds
        return count * signature_beat_seconds

    def _update_interval_preview(self) -> None:
        try:
            interval = self._calculate_interval()
        except ValueError as exc:
            if self.interval_preview is not None:
                try:
                    self.interval_preview.configure(text=f"间隔: - ({exc})")
                except tk.TclError:
                    self.interval_preview = None
            self.interval_label.configure(text="间隔: -")
            return

        if self.interval_preview is not None:
            try:
                self.interval_preview.configure(text=f"当前间隔: {interval:.2f} 秒")
            except tk.TclError:
                self.interval_preview = None
        self.interval_label.configure(text=f"间隔: {interval:.2f}s")

    def toggle_running(self) -> None:
        if self.running:
            self.stop()
            return
        self.start()

    def start(self) -> None:
        try:
            self.interval_seconds = self._calculate_interval()
        except ValueError as exc:
            self.error_label.configure(text=str(exc))
            return

        self.current_pool = self._build_pool()
        if not self.current_pool:
            self.error_label.configure(text="至少选择一个根音和一种和弦类型")
            return

        self.error_label.configure(text="")
        self.running = True
        self.start_button.configure(text="暂停")
        self.state_label.configure(text="RUNNING", bg=INK, fg="#ffffff")
        self.show_next_chord(schedule_next=True)

    def stop(self, reason: str | None = None) -> None:
        self.running = False
        self.start_button.configure(text="开始")
        self.state_label.configure(text="PAUSED", bg="#f3f4f6", fg=MUTED)
        if reason:
            self.error_label.configure(text=reason)
        if self.tick_job:
            self.master.after_cancel(self.tick_job)
            self.tick_job = None

    def reset_display(self) -> None:
        self.stop()
        self.last_chord = None
        self.current_chord_type = None
        self.current_shape = None
        self.current_chord_symbol = "Ready"
        self.chord_label.configure(text="Ready", fg=INK)
        self.master.after_idle(self._fit_chord_text)
        self.full_label.configure(text="中文批注将在这里显示")
        self.shape_title_label.configure(text="指法结构 -")
        self._draw_guitar_shape(None)
        self.root_label.configure(text="Root -")
        self.symbol_label.configure(text="English -")
        self.english_label.configure(text="Group -")
        self.progress.configure(value=0)
        self.countdown_label.configure(text="下一次: -")
        self.error_label.configure(text="")
        self.state_label.configure(text="READY", bg="#f3f4f6", fg=MUTED)
        self._update_interval_preview()

    def show_next_chord(self, schedule_next: bool = False) -> None:
        pool = self._build_pool()
        if not pool:
            self.error_label.configure(text="至少选择一个根音和一种和弦类型")
            return

        self.current_pool = pool
        root, chord = self._choose_chord(pool)
        self._display_chord(root, chord)

        if self.running or schedule_next:
            try:
                self.interval_seconds = self._calculate_interval()
            except ValueError as exc:
                self.stop(str(exc))
                return
            self.next_change_at = time.monotonic() + self.interval_seconds
            self._schedule_tick()

    def _choose_chord(self, pool: list[tuple[str, ChordType]]) -> tuple[str, ChordType]:
        if len(pool) == 1 or not self.no_repeat_var.get() or self.last_chord is None:
            root, chord = random.choice(pool)
        else:
            filtered = [(root, chord) for root, chord in pool if (root, chord.key) != self.last_chord]
            root, chord = random.choice(filtered or pool)

        self.last_chord = (root, chord.key)
        return root, chord

    def _display_chord(self, root: str, chord: ChordType) -> None:
        color = random.choice(ACCENT_COLORS)
        self.current_chord_type = chord
        shape = self._selected_guitar_shape(chord)
        self.current_chord_symbol = chord.symbol_name(root)
        self.chord_label.configure(text=self.current_chord_symbol, fg=color)
        self.master.after_idle(self._fit_chord_text)
        self.full_label.configure(text=chord.full_name(root))
        self.current_shape = shape
        self.shape_title_label.configure(text=shape.title if shape else "指法结构 -")
        self._draw_guitar_shape(shape)
        self.root_label.configure(text=f"Root  {root}")
        self.symbol_label.configure(text=f"English  {chord.english_name(root)}")
        self.english_label.configure(text=f"Group  {CATEGORY_LABELS[chord.category]}")
        self.error_label.configure(text="")

        self.master.lift()

    def _schedule_tick(self) -> None:
        if self.tick_job:
            self.master.after_cancel(self.tick_job)
        self.tick_job = self.master.after(100, self._tick)

    def _tick(self) -> None:
        if not self.running:
            self.tick_job = None
            return

        now = time.monotonic()
        remaining = max(0.0, self.next_change_at - now)
        progress = 0.0
        if self.interval_seconds > 0:
            progress = 100.0 * (1.0 - remaining / self.interval_seconds)
        self.progress.configure(value=max(0.0, min(100.0, progress)))
        self.countdown_label.configure(text=f"下一次: {remaining:.1f} 秒")

        if remaining <= 0:
            self.show_next_chord(schedule_next=True)
            return

        self.tick_job = self.master.after(100, self._tick)

    def _on_close(self) -> None:
        if self.tick_job:
            self.master.after_cancel(self.tick_job)
            self.tick_job = None
        self.master.destroy()


def main() -> None:
    root = tk.Tk()
    app = ChordTrainerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
