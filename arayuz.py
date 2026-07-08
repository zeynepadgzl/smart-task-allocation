import customtkinter as ctk
from tkinter import messagebox
import csv
from datetime import datetime

# --- YENİ GRAFİK KÜTÜPHANELERİMİZ ---
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ==========================================
# 0. ARAYÜZ (TEMA) VE STANDART AYARLAR
# ==========================================
ctk.set_appearance_mode("dark")  # Karanlık mod
ctk.set_default_color_theme("blue") 

UZMANLIKLAR = ["Video Kurgu", "Sosyal Medya", "Veri Analizi", "Sponsorluk", "Tasarım", "Lojistik"]

def log_kaydet(mesaj):
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("islem_gecmisi.txt", "a", encoding="utf-8") as dosya:
        dosya.write(f"[{zaman}] {mesaj}\n")

# ==========================================
# 1. ARKA PLAN MOTORLARI (FONKSİYONLAR)
# ==========================================

def uyeleri_listele():
    ekran_kutusu.delete("1.0", ctk.END)
    ekran_kutusu.insert(ctk.END, "--- GÜNCEL EKİP DURUMU ---\n\n")
    try:
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                temiz_satir = satir.strip()
                if temiz_satir:
                    p = temiz_satir.split(",")
                    metin = f"Üye: {p[0]:<12} | Uzmanlık: {p[1]:<15} | İş Yükü: %{p[2]}\n"
                    ekran_kutusu.insert(ctk.END, metin)
    except FileNotFoundError:
        ekran_kutusu.insert(ctk.END, "[!] HATA: members.txt dosyası bulunamadı.")

def uye_ekle():
    dialog = ctk.CTkToplevel(pencere)
    dialog.title("Yeni Üye Ekle")
    dialog.geometry("350x300")
    dialog.attributes("-topmost", True)
    
    ctk.CTkLabel(dialog, text="Üyenin Adı:", font=("Helvetica", 14, "bold")).pack(pady=(20, 5))
    isim_girdi = ctk.CTkEntry(dialog, width=220, placeholder_text="Örn: Ahmet")
    isim_girdi.pack()
    
    ctk.CTkLabel(dialog, text="Uzmanlık Alanı Seçin:", font=("Helvetica", 14, "bold")).pack(pady=(15, 5))
    yetenek_kutu = ctk.CTkComboBox(dialog, values=UZMANLIKLAR, width=220)
    yetenek_kutu.pack()
    
    def kaydet():
        isim = isim_girdi.get()
        yetenek = yetenek_kutu.get()
        if isim and yetenek:
            with open("members.txt", "a", encoding="utf-8") as dosya:
                dosya.write(f"{isim},{yetenek},0\n")
            log_kaydet(f"YENİ ÜYE: '{isim}' ekibe {yetenek} alanında eklendi.")
            messagebox.showinfo("Başarılı", f"{isim} aramıza katıldı! 🥳")
            uyeleri_listele()
            dialog.destroy()
            
    ctk.CTkButton(dialog, text="Ekle", command=kaydet, fg_color="#2ECC71", hover_color="#27AE60", font=("Helvetica", 12, "bold")).pack(pady=25)

def gorev_ata():
    dialog = ctk.CTkToplevel(pencere)
    dialog.title("Görev Ata")
    dialog.geometry("350x300")
    dialog.attributes("-topmost", True)
    
    ctk.CTkLabel(dialog, text="Görev Adı:", font=("Helvetica", 14, "bold")).pack(pady=(20, 5))
    gorev_girdi = ctk.CTkEntry(dialog, width=220, placeholder_text="Örn: Aylık Rapor")
    gorev_girdi.pack()
    
    ctk.CTkLabel(dialog, text="Gereken Uzmanlık:", font=("Helvetica", 14, "bold")).pack(pady=(15, 5))
    yetenek_kutu = ctk.CTkComboBox(dialog, values=UZMANLIKLAR, width=220)
    yetenek_kutu.pack()
    
    def ata():
        gorev_adi = gorev_girdi.get()
        aranan_yetenek = yetenek_kutu.get()
        if not gorev_adi or not aranan_yetenek: return

        en_uygun_uye = None
        en_dusuk_yuk = 101

        try:
            with open("members.txt", "r", encoding="utf-8") as dosya:
                satirlar = dosya.readlines() 
                
            for satir in satirlar:
                temiz_satir = satir.strip()
                if temiz_satir:
                    p = temiz_satir.split(",")
                    isim, yetenek, is_yuku = p[0], p[1], int(p[2])
                    
                    if yetenek == aranan_yetenek:
                        if is_yuku < en_dusuk_yuk:
                            en_dusuk_yuk = is_yuku
                            en_uygun_uye = isim
            
            if en_uygun_uye:
                guncel_uyeler = []
                for satir in satirlar:
                    temiz_satir = satir.strip()
                    if temiz_satir:
                        p = temiz_satir.split(",")
                        isim, yetenek, is_yuku = p[0], p[1], int(p[2])
                        
                        if isim == en_uygun_uye:
                            is_yuku += 20 
                            if is_yuku > 100: is_yuku = 100
                            
                        guncel_uyeler.append(f"{isim},{yetenek},{is_yuku}\n")
                
                with open("members.txt", "w", encoding="utf-8") as dosya:
                    dosya.writelines(guncel_uyeler)
                    
                log_kaydet(f"GÖREV ATANDI: '{gorev_adi}' ({aranan_yetenek}) -> {en_uygun_uye}")
                messagebox.showinfo("Görev Atandı! 🚀", f"'{gorev_adi}' görevi en müsait olan '{en_uygun_uye}' isimli üyeye atandı!")
                uyeleri_listele() 
                dialog.destroy()
            else:
                messagebox.showwarning("Uyarı", f"Ekipte '{aranan_yetenek}' alanında müsait biri yok.")
        except Exception as e:
            messagebox.showerror("Hata", str(e))
            
    ctk.CTkButton(dialog, text="Yapay Zeka ile Ata", command=ata, fg_color="#E67E22", hover_color="#D35400", font=("Helvetica", 12, "bold")).pack(pady=25)

def gorev_tamamla():
    dialog = ctk.CTkToplevel(pencere)
    dialog.title("Görevi Tamamla")
    dialog.geometry("350x200")
    dialog.attributes("-topmost", True)
    
    ctk.CTkLabel(dialog, text="Görevi Bitiren Üye:", font=("Helvetica", 14, "bold")).pack(pady=(20, 5))
    isim_girdi = ctk.CTkEntry(dialog, width=220)
    isim_girdi.pack()
    
    def tamamla():
        tamamlayan = isim_girdi.get()
        if not tamamlayan: return
        
        uye_bulundu = False
        try:
            with open("members.txt", "r", encoding="utf-8") as dosya:
                satirlar = dosya.readlines()
                
            guncel_uyeler = []
            for satir in satirlar:
                temiz_satir = satir.strip()
                if temiz_satir:
                    p = temiz_satir.split(",")
                    isim, yetenek, is_yuku = p[0], p[1], int(p[2])
                    
                    if isim.lower() == tamamlayan.lower():
                        uye_bulundu = True
                        is_yuku -= 20
                        if is_yuku < 0: is_yuku = 0
                        log_kaydet(f"GÖREV BİTTİ: {isim} bir görevi tamamladı.")
                        
                    guncel_uyeler.append(f"{isim},{yetenek},{is_yuku}\n")
                    
            if uye_bulundu:
                with open("members.txt", "w", encoding="utf-8") as dosya:
                    dosya.writelines(guncel_uyeler)
                messagebox.showinfo("Harika! ✅", f"{tamamlayan} tebrikler! İş yükün düşürüldü.")
                uyeleri_listele()
                dialog.destroy()
            else:
                messagebox.showwarning("Bulunamadı", f"Ekipte '{tamamlayan}' adında biri yok.")
        except Exception as e:
            messagebox.showerror("Hata", str(e))
            
    ctk.CTkButton(dialog, text="Tamamla", command=tamamla, fg_color="#F1C40F", text_color="black", hover_color="#F39C12", font=("Helvetica", 12, "bold")).pack(pady=20)

def excel_raporu():
    veriler = []
    try:
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                temiz_satir = satir.strip()
                if temiz_satir:
                    veriler.append(temiz_satir.split(","))
                    
        with open("ekip_raporu.csv", "w", encoding="utf-8-sig", newline='') as csv_dosya:
            yazici = csv.writer(csv_dosya)
            yazici.writerow(["Ekip Üyesi", "Uzmanlık Alanı", "Güncel İş Yükü (%)"])
            yazici.writerows(veriler)
            
        log_kaydet("RAPOR: Excel raporu alındı.")
        messagebox.showinfo("Rapor Hazır!", "ekip_raporu.csv klasöre kaydedildi! 📊")
    except Exception as e:
        messagebox.showerror("Hata", str(e))

def gecmisi_goster():
    log_penceresi = ctk.CTkToplevel(pencere)
    log_penceresi.title("Sistem Logları")
    log_penceresi.geometry("600x400")
    log_penceresi.attributes("-topmost", True)
    
    ctk.CTkLabel(log_penceresi, text="🕒 İşlem Geçmişi (Log)", font=("Helvetica", 16, "bold")).pack(pady=15)
    log_tahtasi = ctk.CTkTextbox(log_penceresi, width=550, height=300, font=("Courier", 12), text_color="#2ECC71")
    log_tahtasi.pack()
    
    try:
        with open("islem_gecmisi.txt", "r", encoding="utf-8") as dosya:
            kayitlar = dosya.read()
            if kayitlar: log_tahtasi.insert("0.0", kayitlar)
            else: log_tahtasi.insert("0.0", "Henüz kayıt yok.")
    except FileNotFoundError:
        log_tahtasi.insert("0.0", "Log dosyası henüz oluşmamış.")
    log_tahtasi.configure(state="disabled")

# ==========================================
# 🚀 YENİ ÖZELLİK: CANLI VERİ GÖRSELLEŞTİRME MOTORU
# ==========================================
def canlı_grafik_goster():
    isimler = []
    yukler = []
    
    # 1. Veritabanından güncel sayısal verileri çekiyoruz
    try:
        with open("members.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                temiz_satir = satir.strip()
                if temiz_satir:
                    p = temiz_satir.split(",")
                    isimler.append(p[0])
                    yukler.append(int(p[2]))
    except FileNotFoundError:
        messagebox.showerror("Hata", "members.txt dosyası bulunamadı.")
        return

    if not isimler:
        messagebox.showwarning("Uyarı", "Grafik çizmek için henüz ekipte üye yok!")
        return

    # 2. Grafik için havalı ikinci bir pencere açıyoruz
    grafik_penceresi = ctk.CTkToplevel(pencere)
    grafik_penceresi.title("Ekip İş Yükü Analiz Grafiği")
    grafik_penceresi.geometry("650x500")
    grafik_penceresi.attributes("-topmost", True)

    # 3. Matplotlib ile Grafiği Çiziyoruz (Karanlık moda tam uyumlu bej/lacivert tonları)
    fig, ax = plt.subplots(figsize=(6, 4), facecolor="#1A1A1A") # Arka plan rengi karanlık mod uyumlu
    ax.set_facecolor("#1A1A1A")

    # Şık renk paletimiz
    renkler = ["#3498DB", "#E67E22", "#2ECC71", "#9B59B6", "#F1C40F", "#E74C3C"]
    cubuklar = ax.bar(isimler, yukler, color=renkler[:len(isimler)], width=0.5)

    # Grafik süslemeleri ve başlıkları
    ax.set_title("Ekip Üyelerinin Güncel İş Yükü Dağılımı", color="white", fontsize=14, fontweight="bold", pad=20)
    ax.set_ylabel("İş Yükü (%)", color="white", fontsize=12)
    ax.tick_params(colors="white", labelsize=10) # Yazıları beyaz yapıyoruz
    ax.set_ylim(0, 110) # Y ekseni %0-%110 arası sabitlensin

    # Her çubuğun üzerine anlık yüzde değerini yazma sihirbazı
    for cubuk in cubuklar:
        yukseklik = cubuk.get_height()
        ax.text(cubuk.get_x() + cubuk.get_width()/2., yukseklik + 2,
                f'%{yukseklik}', ha='center', va='bottom', color='white', fontweight='bold')

    # Modern durması için grafiğin dış çerçeve çizgilerini gizliyoruz
    for spine in ax.spines.values():
        spine.set_visible(False)

    # 4. En kritik hamle: Çizdiğimiz bu harika grafiği CustomTkinter penceresine gömüyoruz
    canvas = FigureCanvasTkAgg(fig, master=grafik_penceresi)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=ctk.BOTH, expand=True, pady=20, padx=20)
    
    log_kaydet("GRAFİK: Canlı performans grafiği görüntülendi.")

# ==========================================
# 2. ANA TASARIM (GUI)
# ==========================================

pencere = ctk.CTk()
pencere.title("Akıllı Görev Dağıtım Sistemi")
pencere.geometry("650x750") # Yeni buton için boyutu hafifçe büyüttük

baslik = ctk.CTkLabel(pencere, text="🚀 AKILLI GÖREV SİSTEMİ", font=("Helvetica", 22, "bold"))
baslik.pack(pady=(20, 20))

# --- MODERN BUTONLAR ---
btn_listele = ctk.CTkButton(pencere, text="📋 Ekip Üyelerini Listele", command=uyeleri_listele, width=300, height=35, fg_color="#3498DB", hover_color="#2980B9", font=("Helvetica", 13, "bold"))
btn_listele.pack(pady=6)

btn_gorev_ata = ctk.CTkButton(pencere, text="🤖 Yapay Zeka ile Görev Ata", command=gorev_ata, width=300, height=35, fg_color="#E67E22", hover_color="#D35400", font=("Helvetica", 13, "bold"))
btn_gorev_ata.pack(pady=6)

# YENİ EKKLENEN CANLI ANALİZ BUTONU (Şık bir kırmızı/mercan tonu)
btn_grafik = ctk.CTkButton(pencere, text="📊 Ekip Yükünü Analiz Et (Canlı Grafik)", command=canlı_grafik_goster, width=300, height=35, fg_color="#E74C3C", hover_color="#C0392B", font=("Helvetica", 13, "bold"))
btn_grafik.pack(pady=6)

btn_gorev_tamamla = ctk.CTkButton(pencere, text="✅ Görevi Tamamla (Yük Düşür)", command=gorev_tamamla, width=300, height=35, fg_color="#F1C40F", text_color="black", hover_color="#F39C12", font=("Helvetica", 13, "bold"))
btn_gorev_tamamla.pack(pady=6)

btn_uye_ekle = ctk.CTkButton(pencere, text="👤 Yeni Üye Ekle", command=uye_ekle, width=300, height=35, fg_color="#2ECC71", hover_color="#27AE60", font=("Helvetica", 13, "bold"))
btn_uye_ekle.pack(pady=6)

btn_excel = ctk.CTkButton(pencere, text="📈 Excel (CSV) Raporu Al", command=excel_raporu, width=300, height=35, fg_color="#9B59B6", hover_color="#8E44AD", font=("Helvetica", 13, "bold"))
btn_excel.pack(pady=6)

btn_log = ctk.CTkButton(pencere, text="🕒 İşlem Geçmişini Gör (Log)", command=gecmisi_goster, width=300, height=35, fg_color="#34495E", hover_color="#2C3E50", font=("Helvetica", 13, "bold"))
btn_log.pack(pady=6)

# --- KARA TAHTA ---
ekran_kutusu = ctk.CTkTextbox(pencere, width=500, height=180, font=("Courier", 13))
ekran_kutusu.pack(pady=(20, 10))

uyeleri_listele() 

pencere.mainloop()