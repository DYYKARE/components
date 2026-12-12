# spidder components

The components of [spidder](https://pypi.org/project/spidder/), the framework that compiles Python into web UIs. Twenty of them, from `Button` to `Table`, written in the same Python a spidder app is written in.

```python
from spidder.ui import Button, Card, Dialog, Menu, Table
```

You don't install this repository to use them. They ship inside spidder as `spidder.ui`, so `pip install spidder` already gives you every one. This is where they are developed. Each component is one file, and you can work on it with nothing but spidder installed. No Rust, no Node.

## Try it

```sh
git clone https://github.com/spidder-dev/components
cd components
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install spidder
spidder dev
```

`spidder dev` serves the playground at http://127.0.0.1:8000: every component on one page, with its preview. Save any file and the page reloads.

## What's here

| Path | What it is |
|---|---|
| `components/` | One file per component: `button.py`, `dialog.py` and so on. `styles.py` holds the classes several of them share. |
| `previews/` | One preview app per component, showing what it can do. |
| `playground.py` | The page `spidder dev` serves: every preview, with a menu. |
| `tools/check.py` | The checks CI runs. Run it before you open a pull request. |
| `tools/bundle.py` | Joins `components/` into the one file spidder ships as `spidder.ui`. |

## How a change reaches people

1. A pull request here is checked by CI and reviewed.
2. When spidder prepares a release, it takes a copy of this repository at a chosen commit. `tools/bundle.py` turns that copy into `spidder/ui.py` inside the compiler.
3. The next `pip install -U spidder` has it.

So a change merged here is in the next spidder release, not the one already out.

## Contributing

Fixes, new variants and new components are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how a component is put together, the rules every one follows, and how to add a new one.

## License

[MIT](LICENSE).
