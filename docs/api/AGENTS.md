# API guide maintenance

- Use the export declarations linked from the [API index](README.md) when
  updating import paths or public names. Verify behavior against the owning
  modules and their tests.
- Keep the default package and optional visualization requirements clear.
  Follow the [package guide](../package-guide.md) for setup and test commands.
- When editing descriptions of the coordinate checks or tetrahedron
  measurements, run the [manuscript replay](../manuscript/README.md) in a
  disposable checkout and inspect the resulting JSON receipt.
