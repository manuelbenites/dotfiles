#!/bin/sh
picom --config ~/.config/picom.conf --daemon

run() {
	if ! pgrep $1 ; then
		$@ &
	fi
}

run nm-applet

