[Polska wersja](../pl/INSTRUKCJA.md)

# Art Portal 0.9

September 2026 perception and interaction prototype. Vizard 8.3.1, Windows, Quest 3 PC VR via Link or Air Link.

Open [gallery_hands_art_hallucination_quest3_09.py](../gallery_hands_art_hallucination_quest3_09.py), press F5 and select Desktop or VR (OpenXR). If the default gallery model is missing, a procedural room with geometric panels is generated.

## Optional original model

Place legally obtained gallery.osgb and its dependencies in `VizardEnvironments/worldviz_builtin/` next to the script, or set VIZARD_ENV_ROOT to the parent folder. Other environment selections require their models.

## Controls

| Desktop | Action |
|---|---|
| 1/2, left mouse button | Select and move hand |
| Mouse wheel, Q/E | Depth and finger gap |
| H, R | Toggle hand/navigation mode; reset simulated hands |
| F/G, V, B, 0 | Next/previous effect, toggle portal, boost, clear stereo test |
| ESC, F5 | Exit, restart |

VR: optical hand tracking if supported, otherwise controllers in AUTO mode. Triggers change effect, A toggles portal, B boosts, X resets size. The operator can use the keyboard.

This is a technical demonstration, not a complete five-minute experience. Effects include flicker, image distortion and intense perceptual changes. Avoid these effects for people sensitive to such stimuli; participants must be able to stop immediately if uncomfortable. This is not a clinically validated intervention. BIOPAC is not integrated; see the [starter](../../../template/en/README.md).

Desktop and VR execution are not yet tested for this demo. GPU-intensive stereo shaders require testing.
