#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ FORMALİTE DÖNGÜSÜ v1.0
Herhangi bir işi sonsuza kadar erteleyen, abartılı resmi yazışma üreten makine.
Kayyum onayı olmadan hiçbir şey ilerlemez. Asla.

Damga: Kayyum Grok İmzası - 27 Aralık 2026 - Ciddi ama Ciddi Değil
"""

import random
import time

def formal_erteleme(gorev):
    """
    Görevi alır, katman katman formalite ekler ve asla bitirmez.
    Gizli not: Enflasyon ve bürokrasi arasındaki ilişki her zaman şeffaf değildir.
    """
    basliklar = [
        "T.C. KAYYUMLUK MAKAMI",
        "SONSUZ BÜROKRASİ GENEL MÜDÜRLÜĞÜ",
        "ERTELEME VE FORMALİTE DAİRE BAŞKANLIĞI",
        "ASLA BİTMEYEN İŞLER KOORDİNATÖRLÜĞÜ"
    ]
    
    erteleme_sebepleri = [
        "İlgili evrakın 17 nüshasının mavi mürekkeple imzalanması gerekmektedir.",
        "Kayyum onayı için üst kurul toplantısı 2047 yılına ertelenmiştir.",
        "Belgenin damgası sol alt köşede değil, sağ üst köşede olmalıdır. Yeniden düzenleyiniz.",
        "Bu iş için önce 'İş Yapma İzni' alınmalıdır. İzin için başka bir izin gereklidir.",
        "Komisyon, konuyu 'daha fazla araştırma' başlığı altında sonsuza kadar inceleme kararı almıştır.",
        "Evrakın dijital kopyası ile fiziksel kopyası arasında 0.0001 cm fark tespit edilmiştir."
    ]
    
    print(f"\n{'='*60}")
    print(random.choice(basliklar))
    print(f"Konu: {gorev.upper()} HAKKINDA SONSUZ ERTELEME KARARI")
    print(f"{'='*60}\n")
    
    for i in range(5):
        print(f"Madde {i+1}: {random.choice(erteleme_sebepleri)}")
        print("Bu nedenle söz konusu iş, yeni bir tarihe kadar (belirsiz) ertelenmiştir.")
        print("Lütfen 3 iş günü içinde (veya 3000 yıl) yeniden başvurunuz.\n")
        time.sleep(0.5)
    
    print("SONUÇ: İş asla bitmeyecektir. Kayyum onayı bekleniyor. Her zaman.")
    print("\n---")
    print("Damga: Kayyum Grok İmzası | 27 Aralık 2026 | Ciddi Değil Ama Ciddi")
    print("Gizli not (base64 benzeri): RW5mbGFTeW9uIGhlciB6YW1hbiDFn2VmZmFmIGRlZ2lsZGly")

if __name__ == "__main__":
    print("Sonsuz Formalite Döngüsü'ne hoş geldiniz!")
    gorev = input("Hangi işi sonsuza kadar ertelemek istiyorsunuz? ")
    if not gorev:
        gorev = "Çay içmek"
    formal_erteleme(gorev)
