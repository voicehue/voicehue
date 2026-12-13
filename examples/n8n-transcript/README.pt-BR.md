# Onde retomar a escuta depois de uma pausa no podcast?

Localize a resposta do Beto em `00:00:08,200`. Para conferir como ele entra depois da pergunta, marque o início da reprodução seis décimos de segundo antes, em `00:00:07,600`. Essa margem é uma escolha de edição. Você pode querer ouvir um pouco mais do que vem antes da resposta.

[English](README.md) · [demo.srt](demo.srt) · [workflow.json](workflow.json)

Neste exercício da VoiceHue, vamos trabalhar só com os tempos escritos, sem gravação e sem ouvir nada. O arquivo fictício traz seis legendas numeradas. A terceira ocupa duas linhas. Lia pede atenção, Beto acerta o som da chuva e, mais adiante, pergunta pelo guarda-chuva.

## Faça a conta no papel

Abra uma cópia do `demo.srt` e guarde o original intacto. Para cada legenda a partir da segunda, subtraia do início dela o **fim da legenda anterior**. Se você usar o início da anterior, vai incluir a duração da própria fala na conta.

Comece com um limite de 1.200 ms. Cada intervalo maior ou igual a esse limite abre um novo trecho para revisão. A média dos intervalos não entra na decisão.

Entre as legendas 2 e 3, a conta dá 1.199 ms. Elas ficam juntas. A legenda 3 termina em `00:00:07,000` e a 4 começa em `00:00:08,200`. São exatamente 1.200 ms, então a resposta do Beto abre outro trecho. Antes da legenda 6, o intervalo chega a 6.000 ms.

Confira sua lista antes de abrir o n8n.

| Legendas | Início | Fim | Intervalo anterior |
| --- | --- | --- | --- |
| 1, 2 e 3 | `00:00:00,000` | `00:00:07,000` | `null` |
| 4 e 5 | `00:00:08,200` | `00:00:12,000` | 1.200 ms |
| 6 | `00:00:18,000` | `00:00:20,000` | 6.000 ms |

## Monte a lista no n8n

1. Baixe o `workflow.json`, abra-o em um editor de texto e confira o JavaScript do nó `Index listening ranges` antes de importar o fluxo. No n8n, escolha **Import from File** e selecione o arquivo do computador, sem usar uma URL.
2. Confira os três nós. `Start here` inicia a execução manual. Em `Paste SRT and choose gap`, mantenha a amostra no campo `srt` e o número `1200` em `breakMs`. Use valores fixos nos dois campos, sem expressões.
3. Confira novamente o JavaScript do nó `Index listening ranges` antes de clicar em **Execute workflow**. Pode deixar o fluxo desativado.

Cada item JSON representa um trecho. `startMs` e `endMs` indicam os limites em milissegundos. `gapBeforeMs` registra o intervalo anterior e vale `null` no primeiro trecho. `ids` reúne os números das legendas. `text` conserva as falas e as quebras de linha, inclusive em `Vou repetir.\nPresta atenção!`. O código trata os nomes entre colchetes como texto comum. Ele não identifica locutores, cria capítulos nem mede silêncio no áudio.

Agora mude apenas `breakMs` para `1201` e execute de novo. Com o limite de 1.201 ms, você terá dois trechos, um das legendas 1 a 5 e outro só da 6. Os tempos escritos no SRT continuam iguais. Só mudou o critério de revisão.

## Quando interromper a revisão

Na cópia da amostra, experimente antecipar o início da legenda 4 para `00:00:06,999`. A sobreposição de 1 ms interrompe o fluxo. Confira os dois tempos na fonte antes de corrigir. Deslocar a resposta automaticamente pode esconder um erro no fim da legenda anterior.

O leitor aceita SRT numerado em ordem estritamente crescente, sem sobreposições, com até 5.000 legendas e 500.000 unidades UTF-16. Não aceita VTT.

Use só dados fictícios. O fluxo dispensa chaves e não processa áudio nem faz chamadas de rede. O servidor do n8n pode guardar os dados da execução. Não há garantia de privacidade.

Para obter um SRT de uma gravação real, você pode usar o serviço de [transcrição de podcasts da VoiceHue](https://voicehue.com/pt-br/transcricao-de-podcasts). Essa etapa é opcional, fica fora do exercício e exige o envio do áudio pela internet. Envie apenas gravações que você tenha autorização para compartilhar e transcrever.

Este guia teve apoio de IA na redação. Em 13 de dezembro de 2026, a VoiceHue testou o fluxo localmente pela CLI do n8n self-hosted 2.50.9 com Node.js 24.24.0. O teste não cobriu a interface gráfica, o n8n Cloud nem a versão 3.x.
