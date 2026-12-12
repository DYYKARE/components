"""The picture at the top of the README: real components, compiled by spidder.

To make it again, from the top of the repository:

    spidder build .github/assets/showcase.py --out-dir /tmp/showcase
    python -m http.server -d /tmp/showcase 8000

then screenshot http://127.0.0.1:8000 at 1100 x 580, at twice the pixel density,
and save it as showcase.png.
"""

from spidder import component, state, div
from spidder.ui import Alert, Badge, Button, Card, Checkbox, Progress, Select, Stack, Switch, Table, Tabs, TextField

PEOPLE = [
    {"name": "Ada Lovelace", "role": "Engineer", "status": "Active"},
    {"name": "Grace Hopper", "role": "Admiral", "status": "Away"},
    {"name": "Alan Turing", "role": "Researcher", "status": "Active"},
]

COLUMNS = [
    {"key": "name", "label": "Name", "avatar": True},
    {"key": "role", "label": "Role"},
    {"key": "status", "label": "Status", "badge": {"Active": "green", "Away": "amber"}},
]


@component
def App():
    name, set_name = state("Atlas")
    region, set_region = state("Frankfurt")
    deploy, set_deploy = state(True)
    preview, set_preview = state(False)
    tab, set_tab = state("Members")

    return div(
        className="grid min-h-screen grid-cols-[22rem_1fr] items-start gap-6 bg-zinc-50 p-8",
        children=[
            Card(
                "New project",
                description="Ships on every push to main.",
                icon="plus",
                children=[
                    Stack(
                        gap="md",
                        children=[
                            TextField(name, on_input=set_name, label="Name", hint="Lowercase letters and dashes."),
                            Select(region, ["Frankfurt", "Virginia", "Tokyo"], on_change=set_region, label="Region"),
                            Switch(deploy, on_change=set_deploy, label="Deploy on push", description="Build and ship each commit."),
                            Checkbox(preview, on_change=set_preview, label="Preview pull requests"),
                            Stack(
                                horizontal=True,
                                gap="sm",
                                children=[Button("Create project", icon="check"), Button("Cancel", variant="ghost")],
                            ),
                        ],
                    )
                ],
            ),
            Stack(
                gap="md",
                children=[
                    Card(
                        "Team",
                        children=[
                            Stack(
                                gap="md",
                                children=[
                                    Stack(
                                        horizontal=True,
                                        justify="between",
                                        children=[
                                            Tabs(["Members", "Invites", "Roles"], tab, on_select=set_tab),
                                            Badge("3 online", tone="green", dot=True),
                                        ],
                                    ),
                                    Table(COLUMNS, PEOPLE),
                                ],
                            )
                        ],
                    ),
                    Alert("Deployed", children=["atlas is live in Frankfurt."], tone="success"),
                    Progress(72, label="Storage used"),
                ],
            ),
        ],
    )
