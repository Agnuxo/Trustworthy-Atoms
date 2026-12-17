# Can we trust the atoms?

Agnuxo1Lab · Challenge 1.18 · 3,800 frames at 30 fps. Graphics in English. Each of the two films has its own narration and captions.

|Frames (inclusive)|Scene|Story|
|---|---|---|
|0–266|opening|Raw scene 170, then crosses on each detection. Pose the reliability question.|
|267–629|blind|Show the same field with missed columns marked. Score and F1 disagree.|
|630–949|smoothing|A fixed location in raw and enhanced data, peak and threshold.|
|950–1254|paired|Pairs at identical reference IDs. Show intersection, gains, losses and F1.|
|1255–1610|patches|One simulated 9 × 9 patch and three one-step PixelFlow outputs. Repeat on the same fit without those features.|
|1611–2052|ranking|Report the raw detector across all test images and the five failure counts at half coverage.|
|2053–2418|mixture|Compare pooled and stratified retention. Show the no-promotion decision.|
|2419–2855|alerts|A separate review queue. Show the mathematical ceiling and remaining unmatched detections.|
|2856–3236|transfer|Show central crops from three materials with explicit scales. No independence claim.|
|3237–3537|contrast|Compare smoothing on all three sets. F1 and localization can move in opposite directions.|
|3538–3799|close|Invite inspection of the offline viewer and the unmarked region. Credit the author and tools.|

## Narration

### 0.00 s · opening

Can we trust the atoms? Every white cross in this simulated image matches a reference column. Would you trust this measurement?

¿Podemos fiarnos de los átomos? Cada cruz blanca de esta simulación coincide con una columna de referencia. ¿Te fiarías de la medida?

### 8.90 s · blind

Now look below. The detector missed an entire lattice. Thirty-one correct detections. Twenty-eight missing columns. A score based on detected peaks can miss the gap.

Mira abajo. El detector se saltó una red entera. Treinta y un aciertos. Veintiocho columnas sin detectar. Si solo puntuamos los picos detectados, el hueco puede pasar inadvertido.

### 21.00 s · smoothing

In this experimental image, follow the gold ring. Gaussian smoothing pushes a weak peak below the detection threshold. A missing peak alone cannot prove a vacancy.

En la imagen experimental, sigue el círculo dorado. El filtro gaussiano deja un pico débil por debajo del umbral. La pérdida de un pico no demuestra una vacante.

### 31.67 s · paired

Across ten images, we tracked the same reference positions. Smoothing reduced mean error on common matches, but lost 28 matches and gained only two.

Seguimos las mismas referencias en diez imágenes. El filtrado redujo el error medio en las coincidencias comunes, pero perdió 28 y solo añadió dos.

### 41.83 s · patches

We kept the detector fixed and scored each 9 × 9 patch. PixelFlow updates each cell from its neighbors. Both patch models rank images by the mean score of their detections.

Con el detector fijo, puntuamos parches de 9 × 9. PixelFlow actualiza cada celda según sus vecinas. Ambos modelos ordenan las imágenes por la puntuación media de sus detecciones.

### 53.70 s · ranking

On held-out scenes, any image below 0.8 in F1 fails. Keeping half the views, starter confidence let 479 failures through. Both patch models let through the same four.

En la prueba, falla toda imagen con F1 inferior a 0,8. Al conservar la mitad de las imágenes, la confianza inicial dejó pasar 479 fallos. Ambos modelos de parches dejaron pasar los mismos cuatro.

### 68.43 s · mixture

Take half at each noise level and hundreds of failures return. We required PixelFlow to beat plain patches twice. It tied both times, so we kept starter confidence.

Si retenemos la mitad por nivel de ruido, reaparecen cientos de fallos. PixelFlow debía superar a los parches simples en ambas pruebas. Empató dos veces. Mantenemos la confianza inicial.

### 80.63 s · alerts

Now review the lowest scoring tenth of all detections. PixelFlow flagged 265 more unmatched peaks than plain patches. It caught 39%. The most we could catch was 40%.

Revisemos el diez por ciento con menor puntuación. PixelFlow localizó 265 picos sin pareja más que los parches simples. Localizó el 39 %. El máximo posible era el 40 %.

### 95.20 s · transfer

Only 19 of 94 experimental views passed. Keeping 47 means accepting at least 28 failures. All three rankings shown reached that limit.

Solo 19 de 94 imágenes experimentales superaron el umbral. Al conservar 47, se cuelan al menos 28 fallos. Los tres métodos mostrados llegaron a ese límite.

### 107.90 s · contrast

Smoothing raised pooled F1 in both larger sets. Yet in nine of the ten earlier fields, common matches moved closer while detection got worse.

El suavizado mejoró el F1 global en los dos conjuntos grandes. En nueve de las diez imágenes previas, mejoró la localización común y empeoró la detección.

### 117.93 s · close

Open the viewer, switch the overlays, and change the coverage. Check the raw image for missed regions before you infer a defect.

En el visor puedes alternar las marcas y cambiar la cobertura. Antes de inferir un defecto, revisa las zonas sin marcar del original.
