# Can we trust the atoms?

[Watch in English](https://youtu.be/lU13n5EG75Y) · [Ver en español](https://youtu.be/zkveNVKUC9Q) · [Transcript and storyboard](../presentation/STORYBOARD.md) · [Two-page paper](summary.pdf)

[![Scene 170 and its missed references. Play the English film.](figures/header.png)](https://youtu.be/lU13n5EG75Y)

The opening field has 31 predictions. All 31 match. Look below the marked region and another 28 references appear. The film asks what a ranking of the detected columns can actually tell an operator about the **whole image**. The [interactive viewer](https://agnuxo.github.io/Trustworthy-Atoms/) lets you follow the same references before and after smoothing and change the review budget. Download [the same HTML](../review.html) to use it offline.

## Film and accessibility

Both cuts run 2 min 7 s at 1920 × 1080, 30 fps. Graphics are in English. Voice and on-screen captions follow the selected language. Separate caption tracks and decode reports are included.

|Language|Film|SubRip|WebVTT|Technical check|
|---|---|---|---|---|
|English|[MP4](video/Trustworthy-Atoms-118-EN.mp4)|[SRT](Trustworthy-Atoms-118-EN.srt)|[VTT](Trustworthy-Atoms-118-EN.vtt)|[JSON](video/QA-en.json)|
|Español|[MP4](video/Trustworthy-Atoms-118-ES.mp4)|[SRT](Trustworthy-Atoms-118-ES.srt)|[VTT](Trustworthy-Atoms-118-ES.vtt)|[JSON](video/QA-es.json)|

|From|Question|
|---|---|
|0:00|Can an image with perfect precision fail?|
|0:21|What happens to the *same* reference after a Gaussian filter?|
|0:42|Which information do the two patch readouts share?|
|0:54|How many failures get through at half coverage?|
|1:08|How does the mix of noise levels change the answer?|
|1:21|How many suspect peaks can a reviewer catch in one tenth of the queue?|
|1:35|What is the smallest possible number of failures on the 94-view transfer set?|
|1:48|Does filtering move F1 and localization in the same direction?|
|1:58|What should be checked before inferring a defect?|

## Credits

**Francisco Angulo de Lafuente · Agnuxo1Lab** · [ORCID](https://orcid.org/0009-0001-1634-7063) · [Code and figures](../presentation/BUILD.md)

The [ParticleLocSeg](https://doi.org/10.5281/zenodo.10887716) and [Wei](https://doi.org/10.18126/E73H-3W6N) data are used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptations include crops, contrast scaling for display, filtering, point overlays and plots. See the [source notices](../NOTICE.txt) for authors, papers and software. Reference marks come from the supplied data. Predicted positions come from the challenge starter. All figures represent local measurements. The film includes both simulated and experimental fields.

English and Spanish use synthetic Kokoro voices. OpenAI Codex assisted with analysis, drafting, graphics and production. Claude provided feedback on the protocol, selected error counts and English draft. One earlier editorial request reached its response limit. All coordinates, assignments and metrics were computed locally by the released numerical code.
