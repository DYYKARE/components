# Changelog

What changed in each release of spidder-ui on
[PyPI](https://pypi.org/project/spidder-ui/). `pip install -U spidder-ui`
gets the newest.

## 0.3.1

A fix for `FileThumbnail`. Needs spidder 0.8.0 or newer, as 0.3.0 does.

### Fixed

- `FileThumbnail` can be a list row of its own,
  `[FileThumbnail(f, key=f["name"]) for f in files]`: it always returns one
  element now (#20).

## 0.3.0

File pickers: `FilePicker` for one file and `MultiFilePicker` for several,
picked with a click or dropped. Needs spidder 0.8.0 or newer, the first
with file uploads: `pip install -U spidder spidder-ui`.

### Added

- **`FilePicker`**: one file, chosen with a click or dropped on it. The
  dashed area lifts its icon and fills with the accent while a file is
  dragged over it. Once picked, the file shows as a card with its picture
  (an image's own, or its extension on a page), name and size, and buttons
  to replace or remove it; dropping another file on the card replaces it.
  `FilePicker(file, set_file, accept="image/*", max_size=2_000_000)`.
- **`MultiFilePicker`**: several files, added a few at a time, as a `list`
  of rows or a `grid` of tiles (`view="grid"`, for photos). A header counts
  them, adds up their size and clears them all; a file already in the list
  isn't added twice.
- Both check `accept` and `max_size` for dropped files too, which skip the
  browser's own filter, and `MultiFilePicker` takes `max_files`. A file
  that breaks a limit is turned away with a message naming it and saying
  why ("huge.png can't be used: it's larger than 2 MB.").
- Both take `uploading` and `progress`, `post`'s second and fifth names,
  to show an upload's progress and lock the files while it runs.
- `FileThumbnail(file)`: a picked file's picture, for lists of your own.
- Icons: `upload`, `file` and `image`.

### Changed

- Needs spidder 0.8.0 or newer (was 0.7.0).

## 0.2.0

Your own elements in a Table's cells, and a Checkbox that can be locked.
Needs spidder 0.7.0 or newer: `pip install -U spidder spidder-ui`.

### Added

- **Your own elements in a Table's cells.** `Table(..., cell=lambda row, key:
  ...)` builds a cell from the row and the column's key: a button, a link, any
  component. `None` from the lambda keeps the table's own cell. The lambda can
  use your component's state, so a Remove button can change your list, and
  what it builds updates in place when the row does. Needs spidder 0.7.0,
  which compiles props that build elements.
- `TableCell(column, row)`: the table's own cell, as text, an `Avatar` or a
  `Badge`, for a `cell` lambda to show beside elements of its own.
- `Checkbox(..., disabled=True)`: dimmed, and neither mouse nor keyboard can
  toggle it (#13).

## 0.1.0

The first release as a package of its own. The twenty components are those of
spidder 0.4.0's `spidder.ui`, unchanged: Button, Badge, Avatar, Icon, Card,
Stack, TextField, Checkbox, Switch, Select, Tabs, Alert, Toast, Spinner,
Skeleton, Progress, AsyncView, Dialog, Menu and Table.

Needs spidder 0.5.0 or newer, the first compiler that finds this package once
it is installed. `pip install spidder` installs it too.
