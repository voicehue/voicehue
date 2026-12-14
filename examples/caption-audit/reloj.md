# La prueba del reloj azul

Un museo ficticio quiere dejar 300 milisegundos de silencio antes de cambiar de imagen. La toma dura seis segundos. Quedan **5.700 ms** para la voz. Antes de mirar la tabla, escucha [la primera toma](es-1.mp3) y [la segunda](es-2.mp3). Dibuja el reloj y el arco donde crees que están.

En la primera toma, «sobre el arco de piedra» sitúa el reloj. En la segunda se pide al visitante que mire el arco después de buscar el reloj. Se pierde la relación espacial. Para revisar tu texto, escucha una línea con el [lector de texto en voz alta](https://voicehue.com/es/lector-de-texto-en-voz-alta?utm_source=github&utm_medium=referral&utm_campaign=reloj_lector_es) antes de abrir el dibujo. Si solo puedes identificar dos objetos, falta una indicación.

## Mantén el guion fijo

Para las dos últimas tomas usamos la misma frase, con dos voces Standard y la velocidad predeterminada.

> Busca el reloj azul sobre el arco de piedra. Luego cruza la plaza.

| Toma | Voz | Duración completa | Margen tras reservar la pausa |
|---|---|---:|---:|
| [1](es-1.mp3) | Estrella | 5,184 s | +516 ms |
| [2](es-2.mp3) | Estrella | 6,456 s | −756 ms |
| [3](es-3.mp3) | Estrella | 5,856 s | −156 ms |
| [4](es-4.mp3) | Rodrigo | 4,075 s | +1.625 ms |

La toma 3 entra en seis segundos, pero solo deja 144 ms de silencio adicional. La 4 deja más margen. Para una [comparación de voces](https://voicehue.com/es/voz-ia?utm_source=github&utm_medium=referral&utm_campaign=reloj_dos_voces_es), guarda el mismo texto y la misma puntuación con dos voces y anota los tiempos antes de cambiar la velocidad. Estos cuatro archivos no permiten decidir qué voz funciona mejor en todos los guiones.

## Repite la prueba sin instalar nada

Para ensayar una línea breve puedes abrir la [prueba de texto a voz sin registro](https://voicehue.com/es/texto-a-voz-gratis?utm_source=github&utm_medium=referral&utm_campaign=reloj_prueba_es), elegir una voz Standard disponible y escucharla sin subir tus grabaciones. Si quieres comprobar los archivos de esta carpeta sin conexión, ejecuta `python3 audit.py --slot-ms 6000 --tail-ms 300`. Repite la prueba con una pausa de 100 ms. La toma 3 pasa a tener 44 ms de margen. Las dos pausas son decisiones de edición para este ejercicio.

El equipo de VoiceHue creó las grabaciones sintéticas para esta práctica. Las duraciones incluyen todo el archivo. Los guiones y los resultados de transcripción se pueden consultar en [clips.csv](clips.csv).
