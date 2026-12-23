# Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
eONpy has had no release.

## [Unreleased]

### Changed

- `import eONpy` gives the names of
  [pyeonclient](https://pypi.org/project/pyeonclient/) and a
  `DeprecationWarning`. The package needs Python 3.12 or newer, as pyeonclient
  does.

### Removed

- The build with Meson and its environment. It asked for a subproject and a
  source file that were never added.

[Unreleased]: https://github.com/TheochemUI/eONpy/commits/main
