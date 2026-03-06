# Compatibilidad con global_hotkeys en Linux usando pynput.
# API: register_hotkeys(bindings), clear_hotkeys(), start_checking_hotkeys()

from threading import Thread
import time
from pynput import keyboard

# Mapeo nombre string -> Key de pynput (minúsculas como en el código original)
_KEY_MAP = {
    "shift": keyboard.Key.shift,
    "control": keyboard.Key.ctrl,
    "ctrl": keyboard.Key.ctrl,
    "alt": keyboard.Key.alt,
}
for i in range(1, 13):
    _KEY_MAP[f"f{i}"] = getattr(keyboard.Key, f"f{i}", None)
# Letras y números se usan como char
for c in "abcdefghijklmnopqrstuvwxyz0123456789":
    _KEY_MAP[c] = c


def _to_pynput_key(key_str):
    k = str(key_str).lower().strip().strip('"')
    if k in _KEY_MAP:
        return _KEY_MAP[k]
    if len(k) == 1:
        return k
    return None


def _normalize_pressed_key(k):
    """Convierte tecla física a forma canónica para comparar con key_set."""
    if hasattr(k, 'name') and k.name:
        name = k.name.lower()
        if name in ('shift', 'shift_l', 'shift_r'):
            return keyboard.Key.shift
        if name in ('ctrl', 'control', 'ctrl_l', 'ctrl_r'):
            return keyboard.Key.ctrl
        if name in ('alt', 'alt_l', 'alt_r', 'alt_gr'):
            return keyboard.Key.alt
        if name.startswith('f') and name[1:].isdigit():
            return getattr(keyboard.Key, name, k)
    if isinstance(k, str) and len(k) == 1:
        return k
    return k


class HotkeyChecker:
    def __init__(self):
        self.bindings = []  # list of (frozenset keys, press_callback, release_callback)
        self.currently_pressed = set()
        self.triggered = set()  # id(binding) que ya dispararon press en este "hold"
        self._listener = None
        self._running = False

    def _normalize_binding(self, binding):
        """Convierte [modifiers..., key] en frozenset de Keys para comparar."""
        keys = []
        for part in binding:
            p = _to_pynput_key(part)
            if p is not None:
                keys.append(p)
        return frozenset(keys) if keys else None

    def clear_bindings(self):
        self._running = False
        if self._listener:
            try:
                self._listener.stop()
            except Exception:
                pass
            self._listener = None
        self.bindings.clear()
        self.currently_pressed.clear()
        self.triggered.clear()

    def register_hotkey(self, key, modifiers, press_callback, release_callback=None):
        binding_list = list(modifiers) + [key]
        key_set = self._normalize_binding(binding_list)
        if not key_set:
            return False
        self.bindings.append((key_set, press_callback, release_callback))
        return True

    def _on_press(self, key):
        try:
            canonical = _normalize_pressed_key(key)
            if canonical is not None:
                self.currently_pressed.add(key)
                self.currently_pressed.add(canonical)
        except Exception:
            pass

    def _on_release(self, key):
        try:
            canonical = _normalize_pressed_key(key)
            if canonical is not None:
                self.currently_pressed.discard(key)
                self.currently_pressed.discard(canonical)
        except Exception:
            pass

    def _check_loop(self):
        while self._running:
            time.sleep(0.02)
            current_canonical = set()
            for k in self.currently_pressed:
                c = _normalize_pressed_key(k)
                if c is not None:
                    current_canonical.add(c)
            for key_set, press_cb, release_cb in self.bindings:
                if key_set <= current_canonical:
                    bid = id(key_set)
                    if bid not in self.triggered:
                        self.triggered.add(bid)
                        if press_cb:
                            try:
                                press_cb()
                            except Exception:
                                pass
                else:
                    bid = id(key_set)
                    if bid in self.triggered:
                        self.triggered.discard(bid)
                        if release_cb:
                            try:
                                release_cb()
                            except Exception:
                                pass

    def start_checking_hotkeys(self):
        if self._listener and self._running:
            return
        self._running = True
        self._listener = keyboard.Listener(on_press=self._on_press, on_release=self._on_release)
        self._listener.start()
        Thread(target=self._check_loop, daemon=True).start()

    def shutdown_checker(self):
        self._running = False
        if self._listener:
            try:
                self._listener.stop()
            except Exception:
                pass
            self._listener = None


_hotkey_checker = HotkeyChecker()


def register_hotkey(key, modifiers, press_callback, release_callback=None):
    return _hotkey_checker.register_hotkey(key, modifiers, press_callback, release_callback)


def register_hotkeys(bindings):
    for binding, keydown_fn, keyup_fn in bindings:
        key = binding[-1]
        modifiers = list(binding[:-1])
        _hotkey_checker.register_hotkey(key, modifiers, keydown_fn, keyup_fn)


def clear_hotkeys():
    _hotkey_checker.clear_bindings()


def start_checking_hotkeys():
    _hotkey_checker.start_checking_hotkeys()


def stop_checking_hotkeys():
    _hotkey_checker.shutdown_checker()


def restart_checking_hotkeys():
    stop_checking_hotkeys()
    time.sleep(0.2)
    start_checking_hotkeys()


def remove_hotkey(key, modifiers):
    # clear + re-register restantes no implementado; clear_hotkeys se usa antes de register
    return True


def remove_hotkeys(bindings):
    return True
