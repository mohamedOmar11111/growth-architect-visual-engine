# Growth Architect Visual Engine

Programmatic pipeline for the "Forensic Noir" brand identity of **Mohamed Omar (The Growth Architect)**.

## Workflow
1.  **Input:** Place high-contrast raw images in `/assets`.
2.  **Process:** Run `python engine.py`.
3.  **Output:** High-contrast, grid-aligned, branded visuals in `/output`.

## Brand Layer
The engine applies:
- High-contrast B&W processing.
- Architectural grid overlay (requires `assets/grid.png`).
- Film grain texture (requires `assets/grain.png`).
- Logo placement (requires `assets/logo.png`).
