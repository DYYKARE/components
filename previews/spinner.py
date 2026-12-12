from spidder import component, div
from components.spinner import Spinner
from components.stack import Stack


@component
def SpinnerDemo():
    return div(
        className="flex flex-col items-center gap-6",
        children=[
            Stack(
                horizontal=True,
                gap="lg",
                children=[Spinner(size="sm"), Spinner(), Spinner("Saving", size="lg"), Spinner("")],
            ),
            Stack(
                horizontal=True,
                gap="lg",
                children=[
                    Spinner(variant="dots", size="sm"),
                    Spinner("Thinking", variant="dots"),
                    Spinner("", variant="dots", size="lg"),
                ],
            ),
        ],
    )
