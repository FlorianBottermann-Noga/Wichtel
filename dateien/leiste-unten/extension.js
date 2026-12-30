// SPDX-License-Identifier: GPL-2.0-or-later
// Copyright 2026 Florian Bottermann-Noga (SlowAutomatics)
//
// Setzt Ubuntus obere Leiste an den unteren Bildschirmrand. Menüs klappen dort von selbst nach oben auf.
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';

export default class LeisteUnten extends Extension {
    enable() {
        const {layoutManager} = Main;
        this._setzen = () => {
            const m = layoutManager.primaryMonitor;
            if (m)
                layoutManager.panelBox.set_position(m.x, m.y + m.height - layoutManager.panelBox.height);
        };
        this._bildschirm = layoutManager.connect('monitors-changed', this._setzen);
        this._hoehe = layoutManager.panelBox.connect('notify::height', this._setzen);
        this._setzen();
    }

    disable() {
        const {layoutManager} = Main;
        layoutManager.disconnect(this._bildschirm);
        layoutManager.panelBox.disconnect(this._hoehe);
        this._setzen = null;
        const m = layoutManager.primaryMonitor;
        if (m)
            layoutManager.panelBox.set_position(m.x, m.y);
    }
}
