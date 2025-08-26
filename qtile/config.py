import subprocess
import os
import libqtile.resources

from libqtile.config import Key, Screen, Group, Drag, Click
from libqtile.lazy import lazy
from libqtile import layout, bar, widget, hook
from libqtile.utils import guess_terminal

WALLPAPER = "~/.config/qtile/wallpapers/wallpaper2.jpg"

terminal = "alacritty"
mod = "mod4"
fontfamily = "Caskaydia Cove Nerd Font Bold"

keys = [
    Key([mod], "w", lazy.window.kill()),
    Key([mod, "control"], "r", lazy.reload_config()),
    Key([mod, "control"], "q", lazy.shutdown()),
    Key([mod], "r", lazy.spawncmd()),
    # MonadTall Bindings
    Key([mod], "h", lazy.layout.left()),
    Key([mod], "l", lazy.layout.right()),
    Key([mod], "j", lazy.layout.down()),
    Key([mod], "k", lazy.layout.up()),
    Key([mod, "shift"], "h", lazy.layout.swap_left()),
    Key([mod, "shift"], "l", lazy.layout.swap_right()),
    Key([mod, "shift"], "j", lazy.layout.swap_down()),
    Key([mod, "shift"], "k", lazy.layout.swap_up()),
    Key([mod], "o", lazy.layout.maximize()),
    # Default apps
    # Key([mod], "e", lazy.spawn("thunar")),
    Key([mod], "b", lazy.spawn("opera")),
    Key([mod], "Return", lazy.spawn("alacritty")),
    # Control volume audio
    Key([], "F4", lazy.spawn("amixer sset Master toggle")),
    Key([], "F3", lazy.spawn("amixer sset Master 5%+")),
    Key([], "F2", lazy.spawn("amixer sset Master 5%-")),
    # Bluetooth controls
    Key([mod], "F12", lazy.spawn("alacritty -e bluetoothctl")),
]



mouse = [
    Drag(
        [mod],
        "Button1",
        lazy.window.set_position_floating(),
        start=lazy.window.get_position(),
    ),
    Drag(
        [mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()
    ),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]

widget_defaults = dict(
    font=fontfamily,
    fontsize=12,
    padding=2,
)

groups = [
    Group(i)
    for i in [
        "1",
        "2",
        "3",
        "4",
        "5",
    ]
]


for i, group in enumerate(groups):
    actual_key = str(i + 1)
    keys.extend(
        [
            # Switch to workspace N
            Key([mod], actual_key, lazy.group[group.name].toscreen()),
            # Send window to workspace N
            Key([mod, "shift"], actual_key, lazy.window.togroup(group.name)),
        ]
    )

colorpalette_1 = "#3bcb8b"
colorpalette_2 = "#ffffff"
colorpalette_3 = "#0f101a"
colorpalette_4 = "#ff6c6b"
colorpalette_5 = "#98be65"
colorpalette_6 = "#da8548"
colorpalette_7 = "#c678dd"
colorpalette_8 = "#46d9ff"
colorpalette_9 = "#3b4252"
colorpalette_10 = "#a9a1e1"

layouts = [
    layout.MonadTall(
        margin=10,
        border_normal=colorpalette_3,
        border_focus=colorpalette_9,
        border_width=1,
    ),
]


screens = [
    Screen(
        top=bar.Bar(
            [
                widget.TextBox(
                    text="󰕈",
                    fontsize=18,
                    padding=10,
                    ),
                widget.GroupBox(
                    fontsize=12,
                    highlight_method="block",
                    rounded=True,
                    borderwidth=0,
                    padding_x=8,
                    active=colorpalette_2,
                    inactive=colorpalette_2,
                    this_current_screen_border=colorpalette_1,
                    disable_drag=True,
                ),
                widget.Prompt(
                    padding=12,
                    ),
                widget.Spacer(),
                widget.Net(
                    format="Net:{down:.0f}{down_suffix} ↓↑ {up:.0f}{up_suffix}",
                    foreground=colorpalette_4,
                    padding=7,
                ),
                widget.CPU(
                    format="Cpu {load_percent:.0f}%",
                    foreground=colorpalette_5,
                    padding=7
                ),
                widget.Memory(
                    format="Ram {MemUsed:.0f}{mm}",
                    foreground=colorpalette_6,
                    padding=7
                ),
                widget.Bluetooth(
                    adapter_format="{name}: {connected_devices}",
                    default_text="BT {connected_devices}",
                    device_battery_format= " {battery}%",
                    default_show_battery=True,
                    foreground=colorpalette_7,
                    padding=7,
                ),
                widget.Volume(
                    fmt="Vol:{}",
                    foreground=colorpalette_10,
                    mute_format="",
                    padding=7,
                ),
                widget.Clock(
                    format="%H:%M %d/%m/%y",
                    foreground=colorpalette_8,
                    padding=7,
                ),
                widget.QuickExit(
                    foreground=colorpalette_4,
                    countdown_format="{}",
                    countdown_start=10,
                    default_text="",
                    fontsize=14,
                    padding=7
                ),
                widget.TextBox(
                    text=" ",
                ),
            ],
            28,
            background=colorpalette_3,
            opacity=0.90,
            margin=[10,10,0,10]
        ),
        wallpaper=WALLPAPER,
        wallpaper_mode="stretch",
    ),
]


@hook.subscribe.startup
def autostart():
    home = os.path.expanduser("~/.config/qtile/autostart.sh")
    subprocess.call([home])
