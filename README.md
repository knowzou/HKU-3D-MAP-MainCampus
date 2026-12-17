# HKU 3D Map — Main Campus

An editable 3D reconstruction of The University of Hong Kong’s Main Campus, prepared for Blender, web visualization, and community-led refinement. The repository contains a lightweight campus overview, a detailed campus scene, and a separate University Street scene. Reference photographs, finished videos, review renders, and the large offline HTML export are not distributed here.

**Author:** Difan Zou

## Visual Preview

### Main Campus Panorama

Aerial overview showing the campus layout, terrain, building clusters, and connecting routes.

![Aerial panorama of the HKU Main Campus 3D model](previews/campus-panorama.jpg)

### Building and Route Details

The 3×3 gallery highlights the Centennial Campus context, Main Building, Main Library, University Street, Haking Wong Building, Simon K. Y. Lee Hall, Run Run Shaw Building, and the University Street escalators and promenade.

![Nine detailed views of HKU Main Campus buildings and University Street](previews/campus-details-3x3.jpg)

## Included Assets

| Asset | Blender scene | GLB model | Intended use |
|---|---|---|---|
| Campus overview | `blender/scenes/campus-overview.blend` | `models/glb/campus-overview.glb` | Lightweight campus context and quick experiments |
| Main campus | `blender/scenes/hku-main-campus.blend` | `models/glb/hku-main-campus.glb` | Detailed campus scene with an animated camera |
| University Street | `blender/scenes/university-street.blend` | `models/glb/university-street.glb` | Upper and lower levels, escalators, and camera animation |

The Blender scenes are the editable source assets. GLB files are provided for exchange and web viewing; some Blender-specific materials, modifiers, and animation behavior may not transfer exactly. Model coordinates and building identifiers are documented under `metadata/`.

## Download and Open

The large `.blend` and `.glb` files are tracked with **Git LFS**. Install Git and Git LFS, then clone the repository:

```sh
git lfs install
git clone https://github.com/knowzou/HKU-3D-MAP-MainCampus.git
cd HKU-3D-MAP-MainCampus
git lfs pull
```

Open a `.blend` file in Blender 5.3 or later. Image textures used by the delivered Blender scenes are packed into the project files.

### Model download size

The current release contains six model files managed by Git LFS, with a combined file size of **1,170.5 MiB (approximately 1.14 GiB / 1.17 GB)**. This is the aggregate size of all three Blender scenes and all three GLB models; it excludes documentation and preview images. The earlier 818 MiB estimate described the asset set before the standalone University Street GLB was exported. Actual transfer and local storage depend on which assets are fetched and the local Git LFS settings.

## Render a Video with Blender

Open a scene and review its resolution, frame rate, frame range, and output location in **Output Properties**. Choose **Render → Render Animation** to render the animation. You can also render from a terminal:

```sh
blender -b blender/scenes/hku-main-campus.blend -a
```

The scene’s output settings determine the render configuration. Use FFmpeg separately if you want to encode rendered frames as MP4. Results can vary with Blender version, render engine, hardware, and settings. The project provides editable scenes and camera animation; it does not guarantee a byte-for-byte or pixel-identical recreation of previously rendered videos.

## Create a Web Viewer

The repository includes a starter Three.js viewer at `viewer/index.html`. From the repository root, start a local web server:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/viewer/> in a browser. The starter viewer loads the GLB files as separate assets and uses Three.js from a CDN, so an internet connection is required. For an offline viewer, vendor the required web dependencies and preserve their license notices. Blender creates and exports the GLB; HTML visualization is implemented by web code that loads the GLB.

## Continue the Project with GPT-6.3

For AI-assisted modeling, video rendering, or viewer development, use **GPT-6.3 with local file access and terminal/Blender access**. Give it this repository as its working directory and ask it to inspect the project documentation and asset structure before editing. A GPT model without access to your local files and applications cannot open or modify the Blender scenes directly.

The prompt below is a starting point. Replace the requested area or output with your goal, and provide any additional reference images you are entitled to use.

```text
You are working locally in the repository “HKU 3D Map — Main Campus”. You have access to the repository files, terminal, and Blender. Use GPT-6.3-level reasoning and inspect the actual files before making changes.

First read:
- README.md
- LICENSE-MODEL.md, NOTICE.md, and ASSET-LICENSES.csv
- metadata/coordinate-system.md
- metadata/buildings.csv and metadata/anchors.json
- metadata/provenance/final-model-notes.md

Then:
1. Identify the Blender version, scene contents, object naming, materials, packed textures, cameras, animation, render settings, and relevant building IDs. Verify these from the files; do not infer missing details.
2. Work on a copy of the selected scene. Never overwrite the original .blend or GLB files. Keep generated scripts, logs, and renders in a separate local working/output folder.
3. [Describe the building, route, visual refinement, video, or web viewer you want.] Use only reference images or datasets that I provide or that have terms permitting the intended use. Record source URLs, access dates, rights notes, and what each source supports. Do not copy reference photos into the public asset package unless redistribution is allowed.
4. For Blender changes, write a repeatable Blender Python script, run it with the installed Blender version, save a new .blend file, and render preview frames before producing a full video. For a web viewer, load the appropriate GLB as a separate asset; do not embed the large model inside a single HTML file.
5. Compare previews against the supplied reference material and the existing scene. Correct visible issues before final rendering. Do not claim survey accuracy or visual details that the evidence does not establish.
6. At the end, report the files created, commands and software versions used, render settings, checks performed, remaining limitations, and any source or license questions. Preserve the CSDI and third-party attribution requirements in NOTICE.md.
```

## Repository Structure

- `blender/scenes/` — editable Blender scenes.
- `blender/scripts/` — helper scripts, including a University Street GLB export script.
- `models/glb/` — GLB exchange and web-viewing models.
- `metadata/` — building IDs, anchors, coordinates, and model provenance.
- `references/sources.csv` — source and rights metadata for research photographs; the image files themselves are not included.
- `previews/` — rendered screenshots for this README.
- `releases/SHA256SUMS.txt` — SHA-256 checksums for the six model files.
- `LICENSE-CODE.txt`, `LICENSE-MODEL.md`, `NOTICE.md`, and `ASSET-LICENSES.csv` — code, model, and upstream source notices.
- `CONTRIBUTING.md` — guidance for proposed improvements.

## Licensing and Attribution

The scenes combine original project geometry with Hong Kong Government spatial data and third-party materials. Before reusing or redistributing any asset, read `LICENSE-MODEL.md`, `NOTICE.md`, and `ASSET-LICENSES.csv`. Preserve the [CSDI source attribution and terms](https://portal.csdi.gov.hk/csdi-webpage/doc/TNC) when redistributing models that include CSDI data. The project’s license does not relicense underlying government data or third-party materials. Photograph metadata is provided for provenance only and grants no rights to the photographs.

This is an independent community project. It is not affiliated with or endorsed by The University of Hong Kong or the Government of the Hong Kong Special Administrative Region, and it is not a surveying product. See `metadata/provenance/final-model-notes.md` for model scope and known limitations.

## Contributing

Improvements to geometry, labels, coordinates, materials, and documentation are welcome. Follow `CONTRIBUTING.md`; include the affected area, supporting sources, and applicable rights information with each contribution.
