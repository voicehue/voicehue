# Comparar los tiempos de una exportación bilingüe

Los textos se crearon expresamente para esta prueba y se procesaron con el exportador real. No se usó reconocimiento de voz ni traducción automática.

- `original-en.srt` contiene cuatro subtítulos en inglés.
- `es-en.srt` muestra primero el español y después el inglés. Como «MP4» es idéntico en ambos idiomas, aparece una sola vez.
- `es-en-blank.srt` se exportó dejando en blanco la traducción al español del tercer subtítulo. El exportador omitió el bloque completo, incluida la línea «Keep the audio.». El cuarto subtítulo pasó a ser el tercero y conservó su inicio exacto en `00:00:07,000` (7,000 s).

## Comprobar los archivos

Desde esta carpeta, ejecuta cada comando por separado.

```sh
python3 ../compare.py original-en.srt es-en.srt
```

Los cuatro subtítulos conservan sus tiempos de inicio y fin. El resultado esperado es `aligned` (código de salida 0).

```sh
python3 ../compare.py original-en.srt es-en-blank.srt
```

El programa compara por posición y detecta que hay cuatro subtítulos en un archivo y tres en el otro. Devuelve `Error: cue counts differ.` (código de salida 2).

No desplaces toda la pista por un cambio de numeración. La omisión del bloque al dejar la traducción vacía es propia de este exportador. Otros pueden comportarse de otra manera.
