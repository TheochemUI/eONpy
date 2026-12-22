# eONpy

**Use [pyeonclient](https://pypi.org/project/pyeonclient/) for the client of
[eOn](https://eondocs.org) in Python.**

```sh
pip install pyeonclient
```

Its [documentation](https://eondocs.org/user_guide/pyeonclient.html) has examples
for minimizations, saddle searches, nudged elastic bands and ASE.

eONpy was planned as thin bindings to the client, and had no code. The bindings
are now a part of [eOn](https://github.com/TheochemUI/eOn) itself:

| Planned for eONpy                       | In eOn                                                             |
|-----------------------------------------|--------------------------------------------------------------------|
| The extension module `_eclib`           | `pyeonclient._core`, from `client/python/bind`                     |
| A build with eOn as a subproject        | A part of the build of the client, with `-Dwith_pyeonclient=true`  |
| A package for pip, with meson-python    | `pyproject-pyeonclient.toml`, and wheels on PyPI                   |

The package in this repository only forwards: `import eONpy` gives the names of
pyeonclient, and a `DeprecationWarning`. To test that:

```sh
pip install . pytest
pytest
```

## License

MIT. pyeonclient has the BSD 3-Clause License.
