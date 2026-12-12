from __future__ import annotations

from spidder import merge_classes, component, span


# Avatar colours, picked from the name so a person keeps theirs.
AVATAR_TONES = [
    "bg-linear-to-br from-zinc-600 to-zinc-900",
    "bg-linear-to-br from-emerald-400 to-teal-500",
    "bg-linear-to-br from-amber-400 to-orange-500",
    "bg-linear-to-br from-sky-400 to-blue-500",
    "bg-linear-to-br from-rose-400 to-pink-500",
    "bg-linear-to-br from-lime-500 to-green-600",
]


@component
def Avatar(name: str, size: str = "md", className: str = ""):
    """A person's initials in a coloured circle. The colour comes from the
    name, so the same person always gets the same one. `size` is "sm", "md"
    or "lg"."""
    initials = "".join([part[0] for part in name.split()][:2]).upper()
    # Spread over the colours by the initials and the length, so two names
    # of the same length rarely share one.
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    tone = (letters.find(initials[:1]) + letters.find(initials[-1:]) + len(name)) % 6
    return span(
        initials,
        role="img",
        aria_label=name,
        title=name,
        className=merge_classes(
            "inline-flex shrink-0 items-center justify-center rounded-full font-semibold text-white "
        "ring-2 ring-white shadow-[0_1px_2px_rgb(24_24_27/0.15)] "
        + ("size-7 text-[11px] " if size == "sm" else "size-12 text-base " if size == "lg" else "size-9 text-sm ")
        + AVATAR_TONES[tone], className
        ),
    )
