from __future__ import annotations

from typing import Callable

from spidder import merge_classes, button, component, div, span

from .styles import ACCENT_RING


@component
def Switch(checked: bool, on_change: Callable[[bool], None], label: str = "", description: str = "", className: str = ""):
    """An on/off switch, with its label beside it. `on_change` receives the
    new state; clicking the label toggles it too. Its knob stretches while
    pressed and springs across."""
    return div(
        className=merge_classes(
            "flex w-fit items-start gap-3", className
        ),
        children=[
            button(
                type="button",
                role="switch",
                aria_checked="true" if checked else "false",
                aria_label=label,
                on_click=lambda: on_change(not checked),
                className="group/switch relative mt-px inline-flex h-6 w-11 shrink-0 cursor-pointer items-center "
                "rounded-full p-0.5 transition-colors duration-200 ease-out motion-reduce:transition-none " + ACCENT_RING + " "
                + (
                    "bg-accent inset-shadow-[0_1px_2px_rgb(0_0_0/0.25)] "
                    "justify-end"
                    if checked
                    else "bg-zinc-200 inset-shadow-[0_1px_2px_rgb(0_0_0/0.1)] hover:bg-zinc-300 justify-start"
                ),
                children=[
                    span(
                        className="h-5 w-5 rounded-full bg-white shadow-[0_1px_3px_rgb(0_0_0/0.25),0_1px_1px_rgb(0_0_0/0.06)] "
                        "transition-all duration-300 ease-[cubic-bezier(.34,1.56,.64,1)] group-active/switch:w-6 "
                        "motion-reduce:transition-none",
                    ),
                ],
            ),
            span(
                className="flex cursor-pointer flex-col gap-0.5 select-none",
                on_click=lambda: on_change(not checked),
                children=[
                    span(label, className="text-sm font-medium text-zinc-900"),
                    span(description, className="text-sm text-zinc-500") if description else None,
                ],
            )
            if label
            else None,
        ],
    )
