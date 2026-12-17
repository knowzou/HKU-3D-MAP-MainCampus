# Web viewer

`index.html` is a small Three.js viewer source that loads the separate GLB files from `../models/glb/`. It does not embed the models into one large HTML file.

From the repository root, run:

```sh
python3 -m http.server 8000
```

Open `http://localhost:8000/viewer/`. The starter viewer downloads Three.js from jsDelivr, so the first load requires internet access. For offline redistribution, download the exact Three.js files, preserve their license notice, and update the import map.

High-detail GLBs are large; the viewer may need a recent desktop browser and ample memory. The campus overview model is the fastest starting point.
