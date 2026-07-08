import csv

# döngü 6'ya basana kadar tekrarlayacak.
while True:
    print("\n" + "="*40)
    print("      AKILLI GÖREV DAĞITIM SİSTEMİ      ")
    print("========================================")
    print("1 - Ekip Üyelerini Listele")
    print("2 - Yapay Zeka ile Akıllı Görev Ata 🚀")
    print("3 - Görevi Tamamla (İş Yükü Azalt) ✅")
    print("4 - Ekibe Yeni Üye Ekle 👤")
    print("5 - Verileri Excel'e (CSV) Aktar 📈")
    print("6 - Sistemden Çıkış")
    print("-"*40)
    
    secim = input("Lütfen yapmak istediğiniz işlemi seçin (1-6): ")
    
    # ------------------ 1. SEÇENEK ------------------
    if secim == "1":
        print("\n--- GÜNCEL EKİP DURUMU VE İŞ YÜKLERİ ---")
        with open("members.txt", "r", encoding="utf-8") as dosya: #tr tercümanı
            for satir in dosya:
                temiz_satir = satir.strip()
                parcalar = temiz_satir.split(",") #virgüllerde ayırıp kutucukladım
                isim = parcalar[0]
                yetenek = parcalar[1]
                is_yuku = int(parcalar[2])
                print(f"Üye Adı: {isim:<8} | Uzmanlık: {yetenek:<14} | İş Yükü: %{is_yuku}") #sola yasla, hizala
                
    # ------------------ 2. SEÇENEK ------------------
    elif secim == "2":
        print("\n--- YENİ GÖREV GİRİŞİ ---")
        gorev_adi = input("Görevin adını yazın (Örn: Reel Tasarımı): ")
        aranan_yetenek = input("Bu görev için hangi uzmanlık gerekiyor? (video_editing/lojistik/sosyal_medya vs.): ")
        
        en_uygun_uye = None
        en_dusuk_yuk = 101 # iş max 100 olacak o yüzden 101 diyorum
        
        # uygun kişiyi burada bulacağım
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                parcalar = satir.strip().split(",")
                isim = parcalar[0]
                yetenek = parcalar[1]
                is_yuku = int(parcalar[2])
                
                # yetenekler uyuşuyor mu?
                if yetenek == aranan_yetenek:
                    # iş yükü de en düşük iş yükü mü?
                    if is_yuku < en_dusuk_yuk:
                        en_dusuk_yuk = is_yuku
                        en_uygun_uye = isim
        
        # kişiyi seçtik. sonuçları çıktı verelim
        if en_uygun_uye is not None:
            print(f"\n[BAŞARILI] '{gorev_adi}' görevi, %{en_dusuk_yuk} iş yükü ile en müsait olan {en_uygun_uye} isimli üyeye otomatik atanmıştır! 🚀")
            
            guncel_uyeler = [] # new information geçici listesi
            
            # dosya tekrar okunup üyenin iş yükü arttırıldı
            with open("members.txt", "r", encoding="utf-8") as dosya:
                for satir in dosya:
                    parcalar = satir.strip().split(",")
                    isim = parcalar[0]
                    yetenek = parcalar[1]
                    is_yuku = int(parcalar[2])
                    
                    # seçilen kişi ise iş yükünü %20 arttır
                    if isim == en_uygun_uye:
                        is_yuku += 20
                        if is_yuku > 100: is_yuku = 100 # iş yükü 100 ile sınırlandırıldı
                    
                    # güncellemeleri listeye ekledim
                    guncel_uyeler.append(f"{isim},{yetenek},{is_yuku}\n")
            
            # "w"  yazma modu ile dosyayı güncelledik
            with open("members.txt", "w", encoding="utf-8") as dosya:
                dosya.writelines(guncel_uyeler)
                
            print(f"[BİLGİ] {en_uygun_uye} isimli üyenin yeni iş yükü %{is_yuku} olarak veritabanına kaydedildi! 💾")
        else:
            print(f"\n[!] Maalesef ekibinizde '{aranan_yetenek}' uzmanlığına sahip bir üye bulunamadı.")
            
    # ------------------ 3. SEÇENEK ------------------
    elif secim == "3":
        print("\n--- GÖREV TAMAMLAMA ---")
        tamamlayan_uye = input("Görevi bitiren üyenin adını yazın: ")
        
        guncel_uyeler = []
        uye_bulundu = False
        
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                parcalar = satir.strip().split(",")
                isim = parcalar[0]
                yetenek = parcalar[1]
                is_yuku = int(parcalar[2])
                
                # girilen isim dosyadakiyle eşleşince
                if isim.lower() == tamamlayan_uye.lower(): # .lower() büyük-küçük harf duyarlılığını kaldırır
                    uye_bulundu = True
                    is_yuku -= 20 # İş yükünü 20 düşür
                    if is_yuku < 0: is_yuku = 0 # Eksiye düşmesini engelle
                    print(f"\n[HARİKA] {isim} tebrikler! Görevi tamamladığın için iş yükün %{is_yuku} seviyesine indirildi. 🎉")
                
                guncel_uyeler.append(f"{isim},{yetenek},{is_yuku}\n")
        
        if uye_bulundu:
            with open("members.txt", "w", encoding="utf-8") as dosya:
                dosya.writelines(guncel_uyeler)
        else:
            print(f"\n[!] '{tamamlayan_uye}' adında biri bulunamadı. İsmi doğru yazdığınızdan emin olun.")

    # ------------------ 4. SEÇENEK ------------------
    elif secim == "4":
        print("\n--- YENİ ÜYE EKLEME ---")
        yeni_isim = input("Ekibe katılacak yeni üyenin adını yazın: ")
        yeni_yetenek = input("Uzmanlık alanı nedir? (Örn: sponsorluk, tasarim): ")
        
        # 'a' (append) modu var olan dosyayı silmez, en alt satıra yeni veri ekleyerek
        with open("members.txt", "a", encoding="utf-8") as dosya:
            dosya.write(f"{yeni_isim},{yeni_yetenek},0\n")
            
        print(f"\n[BAŞARILI] {yeni_isim} aramıza {yeni_yetenek} uzmanlığıyla katıldı! Başlangıç iş yükü: %0 🥳")

    # ------------------ 5. SEÇENEK ------------------
    elif secim == "5":
        print("\n--- EXCEL (CSV) RAPORU OLUŞTURULUYOR ---")
        
        veriler = []
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                temiz_satir = satir.strip()
                if temiz_satir: # boş satır varsa atlama hatayı önleme
                    parcalar = temiz_satir.split(",")
                    veriler.append(parcalar)
        
        # torbadaki verileri CSV dosyasına yazdırma
        with open("ekip_raporu.csv", "w", encoding="utf-8-sig", newline='') as csv_dosya:
            yazici = csv.writer(csv_dosya)
            
            # Kolon başlıkları
            yazici.writerow(["Ekip Üyesi", "Uzmanlık Alanı", "Güncel İş Yükü (%)"])
            
            # Verileri basmak
            yazici.writerows(veriler)
            
        print("\n[BAŞARILI] 'ekip_raporu.csv' dosyası klasörüne oluşturuldu! 📊")
        print("Artık bu dosyayı Excel'de açıp ekibin performansını grafiklere dökebilirsin.")

    # ------------------ 6. SEÇENEK ------------------
    elif secim == "6":
        print("\nSistemden güvenli bir şekilde çıkış yapıldı. İyi çalışmalar! 👋")
        break
        
    # ------------------ HATALI SEÇİM ------------------
    else:
        print("\n[!] Geçersiz seçim! Lütfen 1 ile 6 arasında bir sayı girin.")