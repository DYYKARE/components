from __future__ import annotations

from typing import Callable

from spidder import after, merge_classes, button, component, div, span

from .icon import Icon
from .styles import ACCENT_RING


@component
def Toast(message: str, on_close: Callable[[], None], seconds: float = 3, tone: str = "info", title: str = "", className: str = ""):
    """A message in the corner of the screen that closes itself after
    `seconds` (a thin bar shows the time left), or when its close button is
    clicked. `tone` is "info", "success" or "error". Show it conditionally
    and hide it in `on_close`::

        Toast("Saved", on_close=lambda: set_saved(False)) if saved else None
    """
    after(seconds, lambda: on_close())
    return div(
        role="status",
        className=merge_classes(
            "fixed right-6 bottom-6 z-50 flex w-84 items-start gap-3 overflow-hidden rounded-2xl "
        "bg-zinc-900/95 p-4 text-sm text-white ring-1 ring-white/10 backdrop-blur-md "
        "shadow-[0_16px_40px_-12px_rgb(0_0_0/0.45)] transition duration-300 ease-[cubic-bezier(.34,1.56,.64,1)] "
        "starting:translate-y-4 starting:scale-95 starting:opacity-0 motion-reduce:transition-none", className
        ),
        children=[
            span(
                className="flex size-7 shrink-0 items-center justify-center rounded-full ring-1 "
                + (
                    "bg-emerald-400/15 text-emerald-400 ring-emerald-400/30"
                    if tone == "success"
                    else "bg-red-400/15 text-red-400 ring-red-400/30"
                    if tone == "error"
                    else "bg-white/10 text-zinc-200 ring-white/20"
                ),
                children=[Icon("check" if tone == "success" else "x" if tone == "error" else "info", size="sm")],
            ),
            div(
                className="flex flex-1 flex-col gap-0.5 pt-0.5",
                children=[
                    span(title, className="font-semibold text-white") if title else None,
                    span(message, className="text-zinc-400" if title else "font-medium text-white"),
                ],
            ),
            button(
                type="button",
                aria_label="Close",
                on_click=on_close,
                className="-m-1 cursor-pointer rounded-md p-1 text-zinc-500 transition hover:bg-white/10 hover:text-white "
                + ACCENT_RING,
                children=[Icon("x")],
            ),
            div(
                style=f"transition-duration: {seconds}s",
                className="absolute inset-x-0 bottom-0 h-0.5 origin-left scale-x-0 transition-transform ease-linear "
                "starting:scale-x-100 "
                + (
                    "bg-linear-to-r from-emerald-400 to-teal-300"
                    if tone == "success"
                    else "bg-linear-to-r from-red-400 to-rose-300"
                    if tone == "error"
                    else "bg-linear-to-r from-white/70 to-white/30"
                ),
            ),
        ],
    )
