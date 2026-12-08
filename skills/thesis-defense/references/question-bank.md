# Question families and follow-ups

Select questions based on the actual study; do not ask all at once in interactive mode.

## Core
1. Apa masalah konkret yang diteliti, siapa yang terdampak, dan apa buktinya? Follow-up: apakah konteks nyata atau asumsi/sintetis?
2. Apa yang belum dijawab penelitian sebelumnya? Follow-up: paper mana, apa desainnya, dan apa yang penelitian ini tambahkan?
3. Mengapa judul, pertanyaan dan metode saling sesuai? Follow-up: apa yang tidak diteliti?
4. Apa variabel bebas, terikat dan kontrol? Follow-up: jika kontrol berubah, klaim apa yang masih sah?
5. Mengapa memilih metode, data dan baseline tersebut? Apa alternatifnya?
6. Bagaimana memastikan kebenaran sistem sebelum mengukur performa? Apa definisi keberhasilan dan kegagalan?
7. Mengapa jumlah pengulangan dan statistik dipilih? Apa unit eksperimen? Bagaimana menangani run gagal, variasi dan data hilang?
8. Apa manfaat praktis dan batas generalisasi? Apa yang diperlukan untuk menerapkan hasil pada konfigurasi lain?

## Kafka / streaming (optional)
- Mengapa replay, bukan live? Apa yang benar-benar sama antar mode?
- Producer menjadwalkan 2.000 pesan/s, broker mengakui 1.200/s, consumer menyelesaikan 1.200/s. Apakah kapasitas maksimum consumer 1.200/s? Expected reasoning: belum; upstream mungkin membatasi beban. Harus menguji bottleneck dan kriteria stabilitas.
- Apa beda read lag, processing backlog dan committed lag? Minta definisi operasional naskah; jangan menganggap offset distance selalu jumlah pesan.
- Mengapa satu partisi dan satu consumer? Apa yang tidak dapat disimpulkan tentang konfigurasi lain?
- Bagaimana menghitung spread, mid dan OHLC, menangani bucket terakhir dan pesan bermasalah? Gunakan definisi dan fixture yang benar-benar ada.
- Mengapa p95 atau p99? Apa arti tail latency, ukuran sampel, estimator dan threshold? p95 tidak intrinsik lebih ketat dari p99.
- Kapan overload, recovery dan drain dinyatakan selesai? Jawab sesuai definisi operasional yang ditetapkan.

## Azure Functions / serverless (optional)
- Dengan volume dan durasi sama, bagaimana memastikan pola trafik benar-benar berbeda dan tercapai?
- Bagaimana mengisolasi efek pola trafik dari perubahan runtime, plan, region, scaling dan payload?
- Apakah semua latensi tinggi adalah cold start? Tidak; perlu bukti klasifikasi dan instrumentasi.
- Apa bedanya biaya aktual, estimasi biaya dan biaya per request berhasil? Apa pengaruh plan dan free grant?
- Jika tidak memiliki mitra perusahaan, apa manfaat eksperimen sintetis dan apa yang tidak dapat diklaim? Kontrol eksperimen bukan bukti representativitas produksi.
- Mengapa tidak melakukan studi migrasi before-after? Jelaskan perbedaan RQ dan data yang dibutuhkan, hanya jika sesuai naskah.

## If stuck
Use a transparent response: `Hal itu belum dapat saya simpulkan dari data yang ada. Untuk memastikan, saya perlu memeriksa ... karena ...`. For a proposal, explain planned measurement or a genuine limitation rather than asserting a result.
