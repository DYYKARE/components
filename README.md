# spidder-ui

The components of [spidder](https://pypi.org/project/spidder/), the framework that compiles Python into web UIs. There are twenty, from `Button` to `Table`, written in the same Python a spidder app is written in.

```python
from spidder.ui import Button, Card, Dialog, Menu, Table
```

## Install

`pip install spidder` installs the components too, so there is usually nothing else to do. To get newer components without waiting for a new spidder:

```sh
pip install -U spidder-ui
```

`spidder --version` names the spidder-ui version your app compiles against. Apps import the components as `spidder.ui` or as `spidder_ui`; both are the same module. spidder-ui needs spidder 0.5.0 or newer.

## Work on the components

The components are developed in [github.com/spidder-dev/components](https://github.com/spidder-dev/components). Each one is a file, and working on one needs nothing but spidder: no Rust, no Node.

```sh
git clone https://github.com/spidder-dev/components
cd components
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install spidder
spidder dev
```

`spidder dev` serves the playground at http://127.0.0.1:8000. It shows every component on one page, each with its preview. Save any file and the page reloads.

| Path | What it is |
|---|---|
| `components/` | One file per component: `button.py`, `dialog.py` and so on. `styles.py` holds the classes several of them share. |
| `previews/` | One preview app per component, showing what it can do. |
| `playground.py` | The page `spidder dev` serves: every preview, with a menu. |
| `tools/check.py` | The checks CI runs. Run it before you open a pull request. |
| `tools/bundle.py` | Joins `components/` into one module, the `spidder_ui/__init__.py` the package ships. |

Fixes, new variants and new components are welcome. The [contributing guide](https://github.com/spidder-dev/components/blob/main/CONTRIBUTING.md) explains how a component is put together, the rules every one follows, and how to add one.

## How a change reaches people

1. A pull request is checked by CI and reviewed.
2. The maintainers release a new spidder-ui to PyPI. `pip install -U spidder-ui` gets it, and so does `pip install spidder` for new installs.
3. spidder's next release also refreshes the copy built into the compiler. The compiler uses that copy only when the package isn't installed beside it.

What changed in each release is in the [changelog](https://github.com/spidder-dev/components/blob/main/CHANGELOG.md).

## License

[MIT](https://github.com/spidder-dev/components/blob/main/LICENSE).
