plugin-skeleton
===============

*A starter template for [errbot](https://errbot.io/) plugins.
Fork and rename, or clone and edit to suit your own plugin.*


Installation
------------

### Using Errbot's `!repos install`

Execute `!repos install errbotio/plugin-skeleton`.

### Using `pip` (entry point package)

```bash
pip install git+https://github.com/errbotio/plugin-skeleton.git
```

Errbot will automatically discover the plugin via the `errbot.plugins` entry point.


Usage
-----

Execute `!help Skeleton` to get an overview of available commands.

### Examples

```text
!example
!hello World
!hello World --favorite-number 42
!plugin config Skeleton {'EXAMPLE_KEY_1': 'custom', 'EXAMPLE_KEY_2': ['a', 'b']}
```


Testing & Development
---------------------

Requires Python 3.12 or newer.

1. Create a virtual environment and install the plugin with development dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install ".[dev]"
   ```

2. Run the test suite:

   ```bash
   pytest -v
   ```

3. Run linting, import sorting, and formatting checks (or install the git pre-commit hook):

   ```bash
   ruff check .
   ruff format --check .
   ```

   To run checks automatically before every commit:

   ```bash
   pre-commit install
   pre-commit run --all-files
   ```


Licence
-------

Released into public domain. Do with it as you wish!
