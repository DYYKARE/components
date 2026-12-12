# Contributing

Thanks for helping. This guide covers what you need to fix a component, add to one, or add a new one. If something here is unclear, open an issue and ask: that's a bug in this guide.

## Set up

You need Python 3.10 or newer and spidder:

```sh
git clone https://github.com/spidder-dev/components
cd components
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install spidder
spidder dev                                         # the playground, at http://127.0.0.1:8000
```

Keep `spidder dev` running while you work. Each save recompiles and reloads the page. If something doesn't compile, the page shows the compiler's error, with the file and line.

## How a component is put together

A component is a Python function marked `@component`. It takes props as parameters and returns elements built with spidder's element functions (`div`, `button`, `span` …). `components/badge.py` is a short one to read first, and `components/button.py` a fuller one.

```python
from __future__ import annotations

from spidder import merge_classes, component, span


@component
def Badge(label: str, tone: str = "slate", dot: bool = False, className: str = ""):
    """A small label. ..."""
    return span(..., className=merge_classes("inline-flex items-center ...", className))
```

A component file may import from three places:

- `spidder`: elements and helpers such as `state`, `merge_classes` and `after`.
- `typing`: `Callable` and `Optional`, for props.
- Other files here, relative to this one: `from .icon import Icon`, `from .styles import ACCENT_RING`.

spidder compiles Python ahead of time, so it handles the subset of Python a UI needs, not all of it. Write things the way the existing components do. If the compiler refuses something, its error says why and usually what to write instead.

## The rules every component follows

These are what make the components feel like one library. Reviews check for them.

1. **`className` comes last, and defaults to `""`.** Put it on the element someone would want to restyle, through `merge_classes(ours, className)`. That makes a class the user passes replace ours where they clash, instead of fighting it.
2. **Write Tailwind classes out in full.** Tailwind finds classes by reading the compiled code, so `f"bg-{tone}-100"` never reaches the CSS. Write each case out, as `Badge` does: `"bg-emerald-50 text-emerald-700" if tone == "green" else ...`.
3. **Draw the main colour in the accent.** Use `bg-accent`, `text-accent-ink`, `ring-accent` and the rest, not a fixed colour like `bg-blue-600`. The user picks the accent with one line in `pyproject.toml`. Uncomment `accent` in this repository's `pyproject.toml` to check your change in another colour.
4. **Keyboard and screen readers work.** Interactive elements are real `button`s and `input`s, and take the shared focus ring, `ACCENT_RING` from `styles.py`. Add the ARIA roles and labels a screen reader needs (see `menu.py` and `dialog.py`). Escape closes what opens.
5. **Movement stops when asked.** Anything that slides, spins, scales or sweeps has a `motion-reduce:` class that turns it off for people who ask their system to reduce motion. A short colour fade on hover is fine as it is.
6. **Props are a promise.** Apps use these names. Add new props with a default, so existing calls keep working. Never rename or remove one in an ordinary change; open an issue first.
7. **Write a docstring.** It goes at the top of the component, says what each prop does, and lists the accepted values for string props like `variant` or `tone`.

## Changing a component

1. Edit its file in `components/`.
2. Show the change in its preview in `previews/`, if it adds something: a new variant gets a button in the preview.
3. Run the checks: `python tools/check.py`.
4. Open a pull request. Say what changed and why, and add a screenshot if it looks different.

## Adding a component

Take `Badge` as the pattern, and say it's called `Kbd`:

1. **`components/kbd.py`** holds the component, following the rules above.
2. **`previews/kbd.py`** holds a `KbdDemo` component that shows its variants. It imports with `from components.kbd import Kbd`.
3. **`tools/bundle.py`**: add `"kbd"` to `ORDER`, after every file it imports from.
4. **`playground.py`**: import `KbdDemo`, add `{"title": "Kbd", "file": "kbd"}` to `PAGES`, and add a `Preview("Kbd", "kbd", children=[KbdDemo()])` line.
5. **`components/__init__.py`**: add `Kbd` to the list of components in its docstring. That docstring is what people see for `spidder.ui` in their editor.
6. **`python tools/check.py`**: it tells you if any of the above is missing.

Every name across `components/` ends up in one module, `spidder_ui` (which apps also import as `spidder.ui`). So a new component, constant or helper needs a name no other file uses; the bundler stops if two clash.

It's worth opening an issue before you build a big component. Then we can agree on its props first.

## The checks

`python tools/check.py` runs what CI runs:

1. every component has a preview and a place on the playground;
2. every file imports as plain Python;
3. the playground compiles, both as `spidder dev` serves it and as a release build;
4. `tools/bundle.py` joins `components/` into one file, and that file compiles. That file is what spidder ships.

CI uses the newest spidder on PyPI. If your change needs something only spidder's unreleased main line has, say so in the pull request.

## What happens after merging

A merged change reaches people with the next release of spidder-ui on PyPI, which the maintainers make (see [Releasing](#releasing)). The docs page for each component, on spidder's website, is updated by the maintainers. You don't need to write it, but a pull request that adds a prop should say what the prop does. A change worth a line in [CHANGELOG.md](CHANGELOG.md) can add it under `Unreleased`.

## Releasing

For maintainers:

1. Set the new version in `pyproject.toml`, and turn `Unreleased` in `CHANGELOG.md` into that version.
2. If the components now need a newer spidder, raise `spidder>=` in `pyproject.toml` to match.
3. Merge to `main`, then `git tag vX.Y.Z && git push origin vX.Y.Z`.

`.github/workflows/release.yml` runs the checks, makes sure the tag matches the version, builds the package, checks the wheel, and publishes it to PyPI with trusted publishing. No token is stored. spidder's next release then refreshes the copy built into the compiler.

## License

By contributing, you agree that your work is released under this repository's [MIT license](LICENSE).
