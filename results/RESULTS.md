# Results: FLEURS Uzbek (uz_uz) test

Lower is better. WER = word error rate, CER = character error rate, after normalization
(see `scripts/score.py`). RTF = processing time / audio length on a 4-thread Intel i5-4590 CPU.

| System | Clips | WER % | CER % | RTF (CPU) |
|---|---:|---:|---:|---:|
| gigaam-multilingual_v2_rnnt-e2e | 200 | 7.0 | 2.0 | 2.12 |
| gigaam-multilingual_v2_rnnt-raw | 200 | 10.0 | 4.1 | 2.12 |

## Worst clips per system

### gigaam-multilingual_v2_rnnt-e2e

- `13498795116305619806.wav` WER 50%
  - ref: 802 11n standarti 2 4 gs va 5 0 gs chastotalarining ikkalasida ham ishlaydi
  - hyp: 802n standarti 2 gc va 5 0g chastotalarning ikkalasida ham ishlaydi
- `10672961266070295482.wav` WER 43%
  - ref: 1963 yili to'g'on qurilganidan keyin butun daryo bo'ylab cho'kindilarni tarqatuvchi mavsumiy suv toshqinlar to'xtadi
  - hyp: 1963 yil do'g'on qurilgandan keyin butun daryo bo'ylab cho'kinlarni tarqaluvchi mavsumiy suv toshqinlari to'xtadi
- `11671265099049572793.wav` WER 41%
  - ref: voqealar sodir bo'lgan vaqt umumiy holda yuqori o'rta asrlar deb ataluvchi yevropa tarixidagi 11 12 va 13 asrlardir m 1000 1300 yillar
  - hyp: voqealar sodir bo'lgan vaqt umumiy holda yuqori o'rta asrlar deb ataluvchi yevropa tarixidagi o'n birinchi o'n ikkinchi va 13 asrdir milodiy minginchi uch yuzinchi yillar
- `10960555773636635794.wav` WER 36%
  - ref: lakkxa singx chappan bhog bhajanni ham taqdim etdi qo'shiqchi raju xandelval unga jo'r bo'ldi
  - hyp: lakha singh chapdan bhok bhajanni ham taqdim etdi qo'shiqchi raju handelwal unga jo'r bo'ldi
- `13785921889430665747.wav` WER 31%
  - ref: apia samoaning poytaxtidir shahar upolu orolida va 40 000 nafardan kamroq aholiga ega
  - hyp: apiya samoaning poytaxtidir shahar upolo orolida va qirq ming nafardan kamroq aholiga ega

### gigaam-multilingual_v2_rnnt-raw

- `13498795116305619806.wav` WER 93%
  - ref: 802 11n standarti 2 4 gs va 5 0 gs chastotalarining ikkalasida ham ishlaydi
  - hyp: sakkiz yuz ikki o'n bir n standarti ikki yu to'rt gc va beshu nol gs chastotalarning ikkalasida ham ishlaydi
- `10672961266070295482.wav` WER 86%
  - ref: 1963 yili to'g'on qurilganidan keyin butun daryo bo'ylab cho'kindilarni tarqatuvchi mavsumiy suv toshqinlar to'xtadi
  - hyp: bir ming to'qqiz yuz oltmish uchinchi yil do'g'on qurilgandan keyin butun daryo bo'ylab cho'kinlarni tarqaluvchi mavsumiy suv toshqinlari to'xtadi
- `11671265099049572793.wav` WER 59%
  - ref: voqealar sodir bo'lgan vaqt umumiy holda yuqori o'rta asrlar deb ataluvchi yevropa tarixidagi 11 12 va 13 asrlardir m 1000 1300 yillar
  - hyp: voqealar sodir bo'lgan vaqt umumiy holda yuqori o'rta asrlar deb ataluvchi yevropa tarixidagi o'n birinchi o'n ikkinchi va o'n uchinchi asrdir milodiy minginchi bir ming uch yuzinchi yillar
- `12386616036586036449.wav` WER 47%
  - ref: 1889 yilda germaniya aqsh va britaniyadan yettita kema bandargohni tark etishini rad etganida bandargoh keskin dengiz to'qnashuvi maskani bo'lgan
  - hyp: bir ming sakkiz yuz sakson to'qqizinchi yilda germaniya aqsh va britaniyadan yettita kema bandargohni tark etishni rad etgan va bandargoh keskin dengiz to'qnashuvi maskani bo'lgan
- `10299627907282155128.wav` WER 47%
  - ref: 1940 yilning 15 avgustida ittifoqchilar janubiy fransiyaga bostirib kirdi bu bosqin ajdar operatsiyasi deb atalgan
  - hyp: bir ming to'qqiz yuz qirqinchi yilning o'n beshinchi avgustida ittifoqchilar janubiy fransiyaga bostirib kirdi bu bosqin ajdar operatsiyasi deb atalgan
