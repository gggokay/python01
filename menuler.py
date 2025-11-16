def anamenu():
    print("╔═════════════════════╗")
    print("║     ETKİN APP       ║") 
    print("╠═════════════════════╣")
    print("║  1-Hesaplamalar     ║")
    print("║  2-Çizimler         ║")
    print("║  3-Oyunlar          ║")
    print("║  5-                 ║")
    print("║  6-                 ║")
    print("║  7-                 ║")
    print("║  8-                 ║")
    print("║  9-                 ║")
    print("║ 10-Çıkış            ║")
    print("║                     ║")
    print("║    Seçimiz nedir?   ║")
    print("╚═════════════════════╝")
    secim = input()
    if secim == '1':
        import moduller.hesaplamalar
        moduller.hesaplamalar.hesapmenu()
    if secim == '2':
        import moduller.cizimler
        moduller.cizimler.cizimmenu()
    if secim == '3':
        import moduller.oyunlar
        moduller.oyunlar.oyunmenu()
anamenu()
