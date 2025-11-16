def cizimmenu():
    print("╔═════════════════════╗")
    print("║     ÇİZİM           ║") 
    print("╠═════════════════════╣")
    print("║  1-Kare çiz         ║")
    print("║  2-Yıldız çiz       ║")
    print("║  3-                 ║")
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
    if secim =="1":
        import moduller.ciz_kare
        
    if secim =="2":
        import moduller.ciz_yildiz
        
        
        
    if secim =="10" : pass 
