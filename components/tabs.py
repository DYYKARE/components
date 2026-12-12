from __future__ import annotations

from typing import Callable

from spidder import merge_classes, button, component, div

from .styles import ACCENT_RING


@component
def Tabs(tabs: list, selected: str, on_select: Callable[[str], None], variant: str = "pills", className: str = ""):
    """A row of tabs, a list of strings. `on_select` receives the tab clicked;
    show its content yourself, e.g. `Panel() if tab == "Panel" else None`.
    `variant` is "pills" (a segmented control) or "underline"."""
    return div(
        role="tablist",
        className=(
            merge_classes(
            "flex gap-2 border-b border-zinc-950/10"
            if variant == "underline"
            else "inline-flex w-fit gap-1 rounded-xl bg-zinc-950/[0.04] p-1 ring-1 ring-inset ring-zinc-950/[0.04]", className
        )
        ),
        children=[
            button(
                tab,
                key=tab,
                type="button",
                role="tab",
                aria_selected="true" if tab == selected else "false",
                on_click=lambda: on_select(tab),
                className="relative cursor-pointer text-sm font-medium transition duration-150 "
                "motion-reduce:transition-none " + ACCENT_RING + " "
                + (
                    (
                        "mb-[-1px] rounded-t-md px-3 pt-1.5 pb-3 after:absolute after:inset-x-2 after:bottom-0 "
                        "after:h-0.5 after:rounded-full after:transition "
                        + (
                            "text-zinc-950 after:bg-accent"
                            if tab == selected
                            else "text-zinc-500 after:bg-transparent hover:text-zinc-800 hover:after:bg-zinc-300"
                        )
                    )
                    if variant == "underline"
                    else (
                        "rounded-lg px-3.5 py-1.5 "
                        + (
                            "bg-white text-zinc-950 ring-1 ring-zinc-950/[0.06] "
                            "shadow-[0_1px_2px_rgb(24_24_27/0.08),0_2px_6px_-2px_rgb(24_24_27/0.06)]"
                            if tab == selected
                            else "text-zinc-500 hover:bg-white/60 hover:text-zinc-900"
                        )
                    )
                ),
            )
            for tab in tabs
        ],
    )
