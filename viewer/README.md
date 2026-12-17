# Web viewer

`index.html` is a small Three.js viewer source that loads the separate GLB files from `../models/glb/`. It does not embed the models into one large HTML file.

Do not open `viewer/index.html` by double-clicking it, and do not use GitHub’s source-code preview. The browser needs HTTP to load ES modules and GLB assets. From the repository root, run:

```sh
python3 -m http.server 8000
```

Open `http://localhost:8000/viewer/`. The viewer automatically loads the lightweight campus overview; use the selector for the high-detail scenes. It downloads Three.js from jsDelivr, so the first load requires internet access. For offline redistribution, download the exact Three.js files, preserve their license notice, and update the import map.

High-detail GLBs are large; the viewer may need a recent desktop browser and ample memory. The campus overview model is the fastest starting point.
