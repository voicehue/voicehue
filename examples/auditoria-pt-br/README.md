# Com ou sem açúcar? Um teste de transcrição em português brasileiro

Trocar uma única palavra pode inverter um pedido. Para conferir uma transcrição, que tal marcar a instrução antes de ler a resposta do sistema?

## Faça o teste às cegas

Ouça [Beatriz](beatriz.mp3) e [Rafael](rafael.mp3). Se o navegador abrir a página do arquivo, use o botão de download do GitHub. Em cada gravação há seis frases. Anote, na ordem, se o café leva açúcar, se a entrega entra no pedido e quando se deve pagar. Só então abra a tabela.

| Trechos | Primeira frase | Segunda frase |
| --- | --- | --- |
| 1 e 2 | Café **com** açúcar. | Café **sem** açúcar. |
| 3 e 4 | **Incluir** a entrega. | **Excluir** a entrega. |
| 5 e 6 | Pague **antes** da entrega. | Pague **depois** da entrega. |

## Como reproduzir

1. Abra a [transcrição em português](https://voicehue.com/pt-br/speech-to-text/portuguese?utm_source=github&utm_medium=referral&utm_campaign=pedido_seis_br). Escolha **Enviar arquivo** e selecione um dos MP3.
2. Confira o idioma falado, português, e o modo **Padrão**. Verifique a cota gratuita exibida antes de iniciar. Os dois arquivos consumiram dez segundos cada no nosso teste. Não é preciso ativar o modo Pro.
3. Em **Texto**, copie o resultado sem corrigi-lo. Repita com o outro arquivo. Confira cada par contra as suas anotações e depois consulte o [CSV com os resultados](comparacao.csv).

Em 16 de dezembro de 2026, as 12 frases transcritas coincidiram com o roteiro, inclusive na pontuação. São seis frases repetidas em duas vozes, não 12 pedidos independentes. Os arquivos duram aproximadamente 9,27 s e 9,22 s. O CSV também traz uma comparação que ignora diferenças de maiúsculas, pontos finais e espaços repetidos, mas preserva os acentos.

## Onde esse teste pode enganar

Usamos o mesmo sistema para produzir e transcrever fala sintética limpa. O resultado não mede a precisão em ligações reais. Compare o áudio com o roteiro antes de atribuir uma divergência ao transcritor. Se a gravação já omitir “sem”, uma transcrição fiel também vai omitir a palavra. Para testar a sua própria voz, grave pedidos fictícios e mantenha a mesma ordem, sem enviar conversas de clientes.

Material da equipe VoiceHue. As vozes são sintéticas, geradas com a modalidade gratuita Standard da VoiceHue. Usamos IA na preparação do texto e da comparação. As duas saídas do modo Padrão foram conferidas com o roteiro.
