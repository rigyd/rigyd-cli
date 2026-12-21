# Changelog

## [1.2.0] - 2026-12-22
- Mesh reduction is gone, because the Rigyd API no longer offers it. A 3D file
  is converted with the triangles it has.
- `rigyd convert` no longer has `--tris`.
- Python: `target_triangle_count` is still accepted by `convert()`,
  `load_model()` and `RigydClient.create_from_file()`, but does nothing. A value
  other than `None` gives a `FutureWarning`. It will be removed in a later
  release.
- 1.1.1 and older keep working. With a triangle count they now get an error
  from the API, before anything is charged.

## [1.1.1] - 2026-12-10
- Package metadata: the repository link points at github.com/rigyd/rigyd-cli.
