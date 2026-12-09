# Interactive 3D System Atlas

The atlas is a lightweight, dependency-free canvas viewer that runs as a static site.

## What it maps

- The whole public portfolio: project hubs and their documented subsystems.
- Focused maps for ORVYN, Zyvanta, MyNotchFR, Viral Engine Commons, VYRO Studio, and MyNotch.
- Node details, source-file links, module relationships, and project status.

The graph is a visual index of repository structure and documented relationships. It is not a neural-network model, learned weights, runtime telemetry, or a claim that proposed architecture is implemented.

## Controls

- Drag empty space to orbit.
- Drag a node to move it.
- Scroll (or pinch on touch screens) to zoom.
- Right-drag or Shift-drag to pan.
- Click a node to inspect its description and source.
- Search for a module, repository, or file.
- Use the project selector to enter a focused map.
- Toggle labels or reset the camera.

## GitHub Pages

The deployment workflow publishes this viewer with the generated contribution graph and public-repository metrics.

One-time repository setting:
1. Open https://github.com/mananmodi1487/mananmodi1487/settings/pages.
2. Under Build and deployment > Source, select GitHub Actions.
3. Save the setting. The next successful workflow run deploys the site.

Expected site URL:
https://mananmodi1487.github.io/mananmodi1487/

Focused map URLs use the repo query parameter, for example:
- ?repo=ORVYN
- ?repo=Zyvanta
- ?repo=mynotchfr
- ?repo=viral-engine
- ?repo=VYRO-Studio
- ?repo=MyNotch
