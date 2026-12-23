# Sand Glass, run by Plasma before anything else starts (~/.config/plasma-workspace/env/sand-glass.sh).
# Turns the theme on only if it fits the installed Plasma and the last login worked. Otherwise: plain Breeze.
_sg=$HOME/.local/lib/sand-glass
_sg_state=$HOME/.local/state/sand-glass
if [ -x "$_sg/switch" ]; then
    mkdir -p "$_sg_state"
    if [ -e "$_sg_state/starting" ]; then
        # Once can be a power cut. Twice in a row on the NVIDIA card: the card may be the reason, so it is left out from then on.
        if [ -e "$_sg_state/drew-on-nvidia" ] && [ -e "$_sg_state/nvidia-failed" ]; then
            echo "two failed logins" > "$_sg_state/no-nvidia"
            rm -f "$_sg_state/nvidia-failed"
            "$_sg/switch" safe "two logins in a row did not finish. The NVIDIA card is not used for the desktop any more; ./install allows it again"
        else
            [ -e "$_sg_state/drew-on-nvidia" ] && touch "$_sg_state/nvidia-failed"
            "$_sg/switch" safe "the last login did not finish. The next one tries Sand Glass again"
        fi
        rm -f "$_sg_state/starting" "$_sg_state/drew-on-nvidia"
    elif [ "$(kwin_wayland --version 2>/dev/null | awk '{print $2}')" != "$(cat "$_sg/built-for")" ] || ! ls /usr/lib/libUnion.so."$(cat "$_sg/built-for")" /usr/lib64/libUnion.so."$(cat "$_sg/built-for")" /usr/lib/*/libUnion.so."$(cat "$_sg/built-for")" 2>/dev/null | grep -q .; then
        "$_sg/switch" safe "Plasma was updated, the theme needs a rebuild"
    elif ! "$_sg/switch" on; then
        "$_sg/switch" safe "switching it on failed" # half of it would crash apps
    else
        touch "$_sg_state/starting" # removed by the autostart entry once the desktop is up
        export QT_PLUGIN_PATH="$_sg/plugins${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}"
        export QT_QUICK_CONTROLS_STYLE=org.kde.union
        # Draw the desktop on the NVIDIA card while a monitor is plugged into it: it is much faster at glass, and the
        # pictures need no trip between the cards. Without a monitor there, Intel draws and saves the battery.
        # `touch ~/.local/state/sand-glass/no-nvidia` turns this off.
        rm -f "$_sg_state/drew-on-nvidia"
        if [ ! -e "$_sg_state/no-nvidia" ]; then
            _sg_first= _sg_rest=
            for _sg_card in /sys/class/drm/card[0-9] /sys/class/drm/card[0-9][0-9]; do
                [ -e "$_sg_card/device/driver" ] || continue
                if [ "$(basename "$(readlink -f "$_sg_card/device/driver")")" = nvidia ] && grep -qx connected "$_sg_card"/card*-*/status 2>/dev/null; then
                    _sg_first=/dev/dri/${_sg_card##*/}
                else
                    _sg_rest=$_sg_rest:/dev/dri/${_sg_card##*/}
                fi
            done
            if [ -n "$_sg_first" ]; then
                export KWIN_DRM_DEVICES="$_sg_first$_sg_rest"
                touch "$_sg_state/drew-on-nvidia"
            fi
            unset _sg_first _sg_rest _sg_card
        fi
    fi
fi
unset _sg _sg_state
