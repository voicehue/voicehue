# Why İZMİR can miss a lookup while IZMIR appears to work

## English

A train announcement editor receives a station label from a timetable. The correctly spelled `İZMİR` fails a default lowercase lookup, yet the unverified `IZMIR` returns İzmir. Accepting that result could put an unconfirmed destination into an announcement.

This example uses six fixed fictional timetable rows and a fixed dictionary with Turkish lowercase keys. Run `node join-routes.mjs` from this directory using Node.js with Turkish Intl support. No API key, network access, extra packages or audio are needed.

Default `toLowerCase()` turns each `İ` into `i` followed by a combining dot (U+0307). The resulting key has seven Unicode code points. `normalize('NFC').toLocaleLowerCase('tr-TR')` produces the five-code-point key `izmir`. The dictionary supplies the display spelling `İzmir`. See [MDN on locale-aware lowercasing](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLocaleLowerCase).

### Dictionary display results / Sözlükteki gösterim biçimleri

`—` = unmatched / eşleşme yok. `?` = unverified hit / doğrulanmamış eşleşme. Each U+0307 in row five represents a separate combining dot.

| Raw label / Ham etiket | `toLowerCase()` | `normalize('NFC').toLocaleLowerCase('tr-TR')` |
|---|---|---|
| `İZMİR` | — | İzmir |
| `IĞDIR` | — | Iğdır |
| `İSTANBUL` | — | İstanbul |
| `ANKARA` | Ankara | Ankara |
| `I` + `U+0307` + `ZMI` + `U+0307` + `R` | — | İzmir |
| `IZMIR` | İzmir (?) | — |

Default lowercasing gives four misses, one unsafe hit and just one confirmed match, `ANKARA`. Turkish lowercasing after NFC gives five confirmed matches. `IZMIR` becomes `ızmır` and remains unresolved. Its intended spelling is unknown.

Preserve the original labels. Use a trusted stop ID when available. Flag conflicting keys for review instead of replacing names automatically. Turkish casing cannot resolve every ASCII spelling or duplicate. A correct lookup establishes neither pronunciation nor quota availability.

## Türkçe

### İZMİR neden eşleşmezken IZMIR eşleşiyor gibi görünüyor?

Tren anonsu hazırlarken tarifedeki `İZMİR` etiketi sözlükte bulunamayabilir. Buna karşılık `IZMIR` için İzmir sonucu çıkabilir. Kaynaktaki yazım doğrulanmadığı için bu sonucu doğrudan anonsa aktarmak risklidir.

Örnekte altı sabit kurmaca tarife satırı ve anahtarları Türkçe küçük harflerle yazılmış sabit bir sözlük kullanılır. Türkçe Intl desteği olan Node.js ile bu dizinde `node join-routes.mjs` komutunu çalıştırın. API anahtarı, ağ bağlantısı, ek paket veya ses dosyası gerekmez.

Varsayılan dönüşümde `İ` harfi, `i` ve ardından gelen bir üst nokta işaretine (U+0307) dönüşür. Tablonun beşinci satırında iki nokta da ayrı ayrı gösterilmiştir. NFC normalizasyonunun ardından Türkçe kurallarıyla küçük harfe çevrilen adın arama anahtarı `izmir` olur. Anonsta kullanılacak `İzmir` yazımı sözlükten gelir.

Varsayılan yöntemle dört satır eşleşmez. Yalnızca `ANKARA` doğrulanır. `IZMIR` eşleşmesine güvenilemez. Türkçe dönüşümle beş eşleşme doğrulanır. `ızmır` anahtarı sözlükte bulunmaz. Kaynakta hangi adın kastedildiği belirsiz kalır.

Özgün yazımları saklayın. Varsa güvenilir bir durak kodu kullanın. Aynı anahtara karşılık gelen çelişkili kayıtları otomatik olarak değiştirmeyin, incelemeye ayırın. Türkçe dönüşüm, ASCII ile yazılmış her adı veya yinelenen kayıtları kendiliğinden çözemez.

> İzmir’den Iğdır’a gidiyoruz.

Doğru eşleşme, telaffuzun doğruluğunu veya kotanın yeterli olduğunu göstermez. [Etkileşimli yazım alıştırmasıyla](https://voicehue.com/guides/turkish-text-to-speech-dotted-i#turkish-case-check) noktalı ve noktasız harfleri karşılaştırabilirsiniz.
