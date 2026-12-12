from __future__ import annotations

from typing import Callable

from spidder import merge_classes, component, input, span

from .icon import Icon


@component
def Checkbox(checked: bool, on_change: Callable[[bool], None], label: str, description: str = "", className: str = ""):
    """A checkbox with its label, and an optional description under it.
    Clicking anywhere on it toggles it; it is a real checkbox underneath, so
    keyboards and forms treat it as one."""
    return label(
        className=merge_classes(
            "group flex w-fit cursor-pointer items-start gap-3 select-none", className
        ),
        children=[
            input(
                type="checkbox",
                checked=checked,
                aria_label=label,
                on_change=on_change,
                className="peer sr-only",
            ),
            span(
                className="mt-px flex size-[18px] shrink-0 items-center justify-center rounded-[6px] "
                "transition duration-150 group-active:scale-90 peer-focus-visible:outline-3 "
                "peer-focus-visible:outline-offset-2 peer-focus-visible:outline-accent/50 "
                "motion-reduce:transition-none "
                + (
                    "bg-accent bg-linear-to-b from-white/15 to-transparent text-accent-contrast ring-1 ring-accent-strong "
                    "inset-shadow-[0_1px_0_rgb(255_255_255/0.18)] shadow-sm shadow-accent/30"
                    if checked
                    else "bg-white text-transparent ring-1 ring-zinc-950/15 shadow-[0_1px_2px_rgb(24_24_27/0.05)] "
                    "group-hover:ring-accent/40"
                ),
                children=[
                    span(
                        className="transition duration-200 ease-[cubic-bezier(.34,1.56,.64,1)] "
                        + ("scale-100 rotate-0 opacity-100" if checked else "scale-0 -rotate-45 opacity-0"),
                        children=[Icon("check", size="sm")],
                    )
                ],
            ),
            span(
                className="flex flex-col gap-0.5",
                children=[
                    span(label, className="text-sm font-medium text-zinc-900"),
                    span(description, className="text-sm text-zinc-500") if description else None,
                ],
            ),
        ],
    )
