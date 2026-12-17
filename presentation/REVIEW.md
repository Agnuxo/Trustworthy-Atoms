# Review of the delivered cuts

The two delivered videos last 126.6667 s. Both use a shared visual master with their own caption and voice tracks. We inspected frames from each of the 11 scenes after encoding. The master passed the local Hyperframes layout check. The release includes the subtitle text, chapter times and two FFmpeg reports.

|Check|Finding and action|
|---|---|
|Opening|The initial field is a simulation. Increased contrast and size of the detection marks and the highlighted ring. The reveal reports all 28 missing references.|
|Interpretation|Separated the mean predicted score from observed F1. Both models kept the same four failures. Added the requirement for two wins and the resulting decision.|
|Comparison|Moved the failure-floor explanation into the speech. Added the 39.97% capture ceiling for the point budget and compared raw against smoothed F1 across the three data sources.|
|Typography|Adjusted long headings and footer spacing. Rechecked a reduced-scale contact sheet for each language. The figures remain available at full size in the viewer.|
|Motion and sound|Checked timing, cut order and caption reserve. The one long quiet interval in English is a 1.86 s pause between transfer and smoothing. No black transition reported by the decoder.|
|Codecs|Both cuts decode to 3,800 1080p H.264 frames at 30 fps. AAC stereo at 48 kHz. Integrated loudness is −16.35 LUFS in English and −16.68 LUFS in Spanish.|

Patches, scores and plotted points come from the released analysis. The narration is computer generated. The report and viewer carry the underlying coordinates, denominators, limitations and attribution. Physical vacancies cannot be inferred from these overlays.
