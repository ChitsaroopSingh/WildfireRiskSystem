def bring_to_front(window, parent):
    window.transient(parent)   # keep popup above its parent
    window.after(250, lambda: (window.lift(), window.focus_force()))