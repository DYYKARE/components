from spidder import component, div
from components.badge import Badge
from components.stack import Stack


@component
def BadgeDemo():
    return div(
        className="flex flex-col items-center gap-4",
        children=[
            Stack(
                horizontal=True,
                gap="sm",
                children=[
                    Badge("Draft"),
                    Badge("Active", tone="green"),
                    Badge("Pending", tone="amber"),
                    Badge("Failed", tone="red"),
                    Badge("Beta", tone="blue"),
                    Badge("New", tone="indigo"),
                ],
            ),
            Stack(
                horizontal=True,
                gap="sm",
                children=[
                    Badge("Online", tone="green", dot=True),
                    Badge("Degraded", tone="amber", dot=True),
                    Badge("Down", tone="red", dot=True),
                    Badge("Offline", dot=True),
                ],
            ),
        ],
    )
