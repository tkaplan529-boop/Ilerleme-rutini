import streamlit as st
import json
import os

st.set_page_config(page_title="Mühendislik ve Sistem Optimizasyonu Yönetim Paneli", layout="wide")

st.title("Mühendislik ve Sistem Optimizasyonu Yönetim Paneli")
st.markdown("Metalurjik süreçler, mekanik modelleme ve endüstriyel süreç analitiği için yapılandırılmış uzun vadeli disiplin matrisi.")

DATA_FILE = "sistem_verileri.json"

# -----------------------------------------------------------------------------
# 1. VARSAYILAN MÜFREDAT VERİTABANI (Hatalar Ayıklandı)
# -----------------------------------------------------------------------------
baslangic_mufredati = {
    "Hafta 1: Atomik Boyut, Kristal Kafes ve Sınır Koşulları": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Demir-Karbon (Fe-C) denge diyagramı, ostenit-ferrit faz dönüşümleri ve BCC/FCC kafes kararlılık analizi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Mikro yüzey topografyası, Ra/Rz pürüzlülük parametreleri ve yüzey temas mekaniği (Hertzian Contact)."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Metal kesmede atomik plastik deformasyon, atomik kayma düzlemleri (slip planes) ve dislokasyon hareketleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Veri toplamaya giriş: Sensör okumaları nasıl sayısal koda dönüşür? Analog-Dijital dönüşüm temelleri."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "ITAB (Isıdan Etkilenen Bölge - HAZ) tane büyüme kinetiği ve mikroyapısal evrimi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Boyutsal tolerans zincirleri. Doğrusal En Kötü Durum (Worst-Case) yığılma analizinin matematiksel altyapısı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Talaş oluşum mekanizmaları: Kayma açısı (Shear Angle) matrisi ve kesme düzlemindeki mikroskopik gerilmeler."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "OEE (Toplam Ekipman Etkinliği) mantığı: Kullanılabilirlik, Performans ve Kalite kayıplarının felsefesi."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Sıvı metal katılaşma mekanizmaları, kaynak banyosunda dendritik büyüme ve segregasyon."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "ISO Geçme Sistemleri (Sıkı, Ara, Gevşek geçmeler) ve şaft-delik tolerans çiftlerinin mekanik sınırları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici takım geometrisi: Talaş açısı (Rake), boşluk açısı (Clearance) ve serbest yüzey aşınması mekanizmaları."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Üretim duruşlarının sınıflandırılması: Planlı vs. Plansız duruşlar ve zaman etüdü temelleri."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak metalurjisinde hidrojen gevrekleşmesi ve soğuk çatlak mekanizmalarının yayılım süreçleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Civatalı bağlantılarda ön gerilme kinetiği, tork-eksenel kuvvet ilişkisi ve mikroskopik gevşeme."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesme sıvılarının tribolojik etkileri: Sınır sürtünmesi, ısı taşınım katsayıları ve mikroyapısal termal şoklar."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Pareto Analizi: '80/20 Kuralı'nın makine arızalarına ve kalite hatalarına manuel olarak uygulanması."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Faz dönüşüm diyagramları ile dikiş geometrisi ilişkisi özet çıkarımı."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Geometrik Boyutlandırma ve Toleranslandırma (GD&T) sembolleri üzerinden teknik resim okuma pratiği."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Kesme hızı, ilerleme ve talaş derinliğinin takım ömrü üzerindeki etkisinin zihinsel modellemesi."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Geçmiş haftanın kalite ve duruş problemlerinin örnek bir Pareto grafiği ile kağıt üzerinde çizimi."}
        }
    },
    "Hafta 2: Analitik Formülasyonlar ve Fiziksel Çözümlemeler": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Karbon Eşdeğeri (CE) hesaplama formülleri ve farklı çelik alaşımlarının kaynak edilebilirlik analizi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "İstatistiksel Tolerans Yığılması: RSS (Root Sum Squares) yöntemi ve temel varyans analizi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Merchant Çemberi Diyagramı üzerinden kesme kuvvetleri (Fc, Ft, Fn, Fs) analizi ve fiziksel vektör çizimi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kayıpların Maliyeti: Hurda, rework (yeniden işleme) ve fire hesaplamalarının standart formülleri."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "CCT (Sürekli Soğuma Dönüşümü) ve TTT diyagramlarının matematiksel okuması; martenzitik kritik soğuma hızları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "DFA (Design for Assembly) prensipleri: Parça sayısını azaltma, simetri ve manuel montaj kolaylığı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Termal gradyanlar: Takım-talaş arayüzündeki sıcaklık dağılımının (ısı bölgelerinin) fiziksel modeli."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Ölçüm Sistemleri Analizi (MSA) temelleri: Tekrarlanabilirlik (Repeatability) ve Uyarlanabilirlik (Reproducibility)."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "t8/5 soğuma süresi denklemleri ve kaynak ısı girdisi (Heat Input) manuel hesaplamaları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Hücresel imalat sistemleri ve Poka-Yoke (Hata Önleme) mekanizmalarının mekanik ve basit elektriksel tasarımı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Frezelemede kesme mekaniği: Giriş ve çıkış talaş kalınlığı, up-milling vs. down-milling kuvvet yönleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Makine bakım metrikleri: MTBF (Arızalar Arası Ortalama Süre) ve MTTR (Tamir İçin Ortalama Süre) matematiği."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Ön ısıtma (Preheating) ve pasolar arası sıcaklık (Interpass Temperature) hesaplama standartları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Montaj hatlarında hat dengeleme (Line Balancing) matematiği: Çevrim süresi (Cycle Time) ve dengeleme kayıpları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Taylor takım ömrü denkleminin (V*T^n = C) çıkarımı ve kesme hızıyla ters orantı ilişkisinin analizi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kalite Kontrol 7 Temel Aracı: Sebep-Sonuç (Kılçık) Diyagramı ve Kontrol Çizelgeleri mantığı."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Soğuma hızı formülleri ile sertlik profili tahminlerinin vaka üzerinden karşılaştırılması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Bir montaj hattının dengelenmesi senaryosu üzerine kağıt üstünde zaman ve iş istasyonu planlaması."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Merchant denklemleri kullanılarak spesifik bir malzemenin kesme enerjisinin hesaplanması."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Haftanın matematiksel formüllerinin ve metriklerinin tek bir formül kağıdında toparlanması."}
        }
    },
    "Hafta 3: Makroskobik Termodinamik ve İstatistiksel Süreçler": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak termodinamiği: Isı iletim mekanizmaları (Fourier kanunu) ve kaynak banyosunda ısı transfer katsayıları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Kinematik kısıtlamalar ve Serbestlik Dereceleri (Degrees of Freedom - DoF). Parçaların montaj sırasındaki statik analizi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici takım aşınma tipleri: Adhezyon, Difüzyon ve Oksidasyon mekanizmalarının kimyasal/fiziksel temelleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "İstatistiksel Proses Kontrole (İPK/SPC) Giriş: Olasılık dağılımları ve normal eğrinin (Çan Eğrisi) üretime yansıması."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kalıntı gerilmelerin (Residual Stress) fiziksel oluşumu: Termal genleşme, daralma ve distorsiyon (çarpılma) tipleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Sürtünme mekaniği: Statik ve kinetik sürtünmenin montaj kuvvetlerine etkisi, presle geçme tolerans hesapları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "İşlenebilirlik (Machinability) kriterleri. Malzeme sertliği, sünekliği ve alaşım elementlerinin işlenebilirliğe etkisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Varyans ve Standart Sapma: Üretimdeki boyutsal veya ağırlık sapmalarının matematiksel olarak ifade edilmesi."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Çok pasolu kaynaklarda pasolar arası termal etkileşim; temperleme (menevişleme) etkisinin fiziksel incelenmesi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Ergonomi ve Zaman Etüdü Temelleri: MTM (Metot Zaman Ölçümü) ve manuel montajda hareket ekonomisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Tırıltı (Chatter) titreşimlerinin fiziği: Kendi kendini uyaran titreşimler ve sistemin doğal frekansı ilişkisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kontrol Grafikleri Tasarımı: X-Bar ve R haritalarının yapısı. Alt/Üst kontrol limitlerinin (UCL/LCL) manuel hesabı."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Gazaltı kaynak (MIG/MAG) ark fiziği: Damla transfer modları (Kısa devre, sprey, küresel) ve akım/voltaj ilişkisi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Darboğaz (Bottleneck) teorisi temel kavramları. Bir montaj hattında darboğaz noktasının kapasiteye matematiksel etkisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Yüzey Bütünlüğü (Surface Integrity): Talaşlı imalatın yüzey altında bıraktığı mikroyapısal hasar ve artık gerilmeler."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Süreç Yeterlilik İndeksleri: Cp ve Cpk nedir? Üretim hattının belirlenen toleranslar içinde kalma kapasitesinin hesabı."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Farklı kaynak distorsiyon senaryoları için önleyici mekanik tedbirlerin tasarlanması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Verilen basit bir montaj hücresi için zaman analizi ve darboğaz tespit pratiği."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "İşlenebilirlik ve yüzey pürüzlülüğü arasında parametrelere dayalı karşılaştırma vaka çalışması."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Basit bir veri setinden (ör: 20 ölçüm) kağıt üzerinde X-Bar kontrol grafiği ve Cpk değeri çıkarma pratiği."}
        }
    },
    "Hafta 4: Karakterizasyon, Süreç Kontrol ve Standartlar": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Tahribatsız Muayene (NDT) Yöntemleri: Ultrasonik, Röntgen (Radyografik), Manyetik Parçacık ve Penetrant fiziksel prensipleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Kılavuzlar ve mastarlar (Jig & Fixtures): Parça sabitleme ekipmanlarının tasarımında altı nokta (3-2-1) konumlama prensibi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici Takım Malzemeleri: Karbür, Cermet, CBN ve Elmas takımların fiziksel özellikleri ve sıcak sertlik (Hot Hardness) kavramı."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Altı Sigma (6 Sigma) felsefesine giriş: DMAIC (Tanımla, Ölç, Analiz Et, İyileştir, Kontrol Et) döngüsünün adımları."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Tahribatlı Testler: Kaynaklı numunelerde Çekme (Tensile), Eğme (Bending) ve Çentik Darbe (Charpy) testlerinin kırılma mekaniği."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Yalın Üretime Giriş: Kanban (Çekme) sistemi, 5S ve JIT (Tam Zamanında Üretim) kavramlarının malzeme akışına etkisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kaplama Teknolojileri: CVD (Kimyasal Buhar Biriktirme) ve PVD (Fiziksel Buhar Biriktirme) yöntemleri ile takım ömrü artışı."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Hata Türleri ve Etkileri Analizi (FMEA) Giriş: Şiddet, Olasılık, Saptanabilirlik ve Risk Öncelik Sayısı (RÖS) hesaplaması."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "WPS (Kaynak Prosedür Şartnamesi) ve PQR (Prosedür Onay Kaydı) standart dokümanlarının okunması ve parametre sınırları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Değer Akış Haritalama (Value Stream Mapping - VSM): Süreçteki katma değerli ve katma değersiz işlemlerin ayrıştırılması."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Makroskopik İlerleme İzleri (Feed Marks): Kinematik pürüzlülük hesaplaması (Rt = f^2 / 8r) ve yüzey geometrisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Makine bakım stratejileri: Reaktif, Önleyici (Preventive) ve Kestirimci (Predictive) bakım arasındaki kavramsal farklar."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak hataları ve NDT bulguları eşleştirmesi: Gözenek (Porosity), Curuf sıkışması ve yetersiz nüfuziyetin radyografik izleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "SMED (Tekli Dakikalarda Kalıp Değişimi) tekniği: İç ayarlar ile dış ayarların ayrılması ve hazırlık (setup) süresinin azaltılması."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "İleri işleme metotlarına genel bakış: EDM (Erozyon), Lazer Kesim ve Su Jeti teknolojilerinin temel fizik kanunları."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kök Neden Analizi (Root Cause Analysis): '5 Neden' (5 Whys) tekniği ile kronik üretim hatalarının derinleşmesi."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Bütünsel Değerlendirme: Bir üretim parçasının tahribatlı ve tahribatsız test planlamasının yapılması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Bütünsel Değerlendirme: Sistematik bir hata senaryosuna FMEA tablosu hazırlayıp RÖS değerlerini belirleme."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Takım malzemesi, kaplama ve ilerleme hızının yüzey pürüzlülüğüne toplam etkisinin analizi."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Son 4 haftanın özeti: Atomik yapıdan başlayan kalite ve mekanik sürecinin sistem standartlarına (WPS, FMEA) nasıl dönüştüğünün raporlanması."}
        }
    }
}

bilimsel_tarih = {
    "Pazartesi": "15 Nisan 1752 - Benjamin Franklin, uçurtma deneyi ile yıldırımın elektriksel yapısını kanıtladı ve paratoner (yıldırımsavar) sistemlerinin mekanik gelişimine temel oluşturdu.",
    "Salı": "12 Kasım 1903 - Lebaudy kardeşler, kontrollü ilk başarılı zeplin uçuşunu gerçekleştirerek aerodinamik sevk ve itki sistemleri tasarımında yeni bir dönem başlattı.",
    "Çarşamba": "17 Aralık 1903 - Wright Kardeşler, ilk motorlu ve kontrollü aerodinamik uçuşu gerçekleştirerek modern havacılık mühendisliğinin miladını yazdı.",
    "Perşembe": "10 Mart 1876 - Alexander Graham Bell, ilk başarılı telefon görüşmesini tamamlayarak elektro-mekanik sinyal iletimi mimarisini kurdu.",
    "Cuma": "2 Aralık 1942 - Enrico Fermi liderliğindeki mühendislik heyeti, Chicago Pile-1 reaktöründe ilk yapay ve kontrollü nükleer zincirleme reaksiyonu gerçekleştirerek nükleer enerji mühendisliği çağını başlattı."
}

# -----------------------------------------------------------------------------
# 2. KALICI DOSYA TABANLI VERİ YÖNETİM FONKSİYONLARI
# -----------------------------------------------------------------------------
def verileri_veritabanindan_yukle():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "mufredat": baslangic_mufredati,
        "ara_notlar": {},
        "gunluk_notlar": {},
        "tamamlanma_durumu": {}
    }

def verileri_veritabanina_kaydet():
    veri_yapisi = {
        "mufredat": st.session_state.mufredat,
        "ara_notlar": st.session_state.ara_notlar,
        "gunluk_notlar": st.session_state.gunluk_notlar,
        "tamamlanma_durumu": st.session_state.tamamlanma_durumu
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(veri_yapisi, f, ensure_ascii=False, indent=4)

# Session State Hafıza Başlatma
if "veriler_yuklendi" not in st.session_state:
    kayitli_veriler = verileri_veritabanindan_yukle()
    st.session_state.mufredat = kayitli_veriler.get("mufredat", baslangic_mufredati)
    st.session_state.ara_notlar = kayitli_veriler.get("ara_notlar", {})
    st.session_state.gunluk_notlar = kayitli_veriler.get("gunluk_notlar", {})
    st.session_state.tamamlanma_durumu = kayitli_veriler.get("tamamlanma_durumu", {})
    st.session_state.veriler_yuklendi = True

# -----------------------------------------------------------------------------
# 3. ANLIK DEĞİŞİKLİK TETİKLEYİCİLERİ (CALLBACKS)
# -----------------------------------------------------------------------------
def tamamlanma_guncelle(anahtar):
    st.session_state.tamamlanma_durumu[anahtar] = st.session_state[f"ui_chk_{anahtar}"]
    verileri_veritabanina_kaydet()

def ara_not_guncelle(anahtar):
    st.session_state.ara_notlar[anahtar] = st.session_state[f"ui_txt_{anahtar}"]
    verileri_veritabanina_kaydet()

def genel_not_guncelle(anahtar):
    st.session_state.gunluk_notlar[anahtar] = st.session_state[f"ui_genel_{anahtar}"]
    verileri_veritabanina_kaydet()

# -----------------------------------------------------------------------------
# 4. SOL MENÜ SEÇİMLERİ
# -----------------------------------------------------------------------------
st.sidebar.header("Parametre Seçimleri")
selected_week = st.sidebar.selectbox("Haftalık Faz:", list(st.session_state.mufredat.keys()))
days = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
selected_day = st.sidebar.selectbox("Gün:", days)

st.header(f"{selected_day} | {selected_week.split(':')[0]}")
st.markdown("---")

current_tasks = st.session_state.mufredat[selected_week][selected_day]

# -----------------------------------------------------------------------------
# 5. ANA EKRAN SEKMELERİ
# -----------------------------------------------------------------------------
tab_gorunum, tab_duzenle = st.tabs(["Günlük Görünüm ve Takip", "Müfredat Düzenleme Alanı"])

# === SEKME 1: GÜNLÜK GÖRÜNÜM, KALICI ARA RAPORLAR VE GÜNLÜK NOTLAR ===
with tab_gorunum:
    completed_count = 0
    
    # Blok 1: 08:15 - 09:45
    k1 = f"{selected_week}_{selected_day}_b1"
    col_t1, col_c1 = st.columns([6, 1])
    with col_t1:
        st.markdown("**08:15 - 09:45** | **Çalışma Bloğu I** [Müfredat Konusu]")
        st.info(current_tasks["08:15 - 09:45"]["is"])
    with col_c1:
        st.write("")
        chk_1 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k1, False), 
                            key=f"ui_chk_{k1}", 
                            on_change=tamamlanma_guncelle, args=(k1,))
        if st.session_state.tamamlanma_durumu.get(k1, False): completed_count += 1
        
    st.markdown("**09:45 - 10:15** | **Aktivite ve Ara Günlüğü I**")
    st.text_input("Bu ara dönemde gerçekleştirilen eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k1, ""), 
                  key=f"ui_txt_{k1}", 
                  on_change=ara_not_guncelle, args=(k1,),
                  placeholder="Gerçekleştirilen teknik adımları giriniz...")
    st.markdown("---")

    # Blok 2: 10:15 - 11:45
    k2 = f"{selected_week}_{selected_day}_b2"
    col_t2, col_c2 = st.columns([6, 1])
    with col_t2:
        st.markdown("**10:15 - 11:45** | **Çalışma Bloğu II** [Müfredat Konusu]")
        st.info(current_tasks["10:15 - 11:45"]["is"])
    with col_c2:
        st.write("")
        chk_2 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k2, False), 
                            key=f"ui_chk_{k2}", 
                            on_change=tamamlanma_guncelle, args=(k2,))
        if st.session_state.tamamlanma_durumu.get(k2, False): completed_count += 1
        
    st.markdown("**11:45 - 13:15** | **Öğle Arası ve Aktivite Günlüğü II**")
    st.text_input("Öğle arası periyodundaki eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k2, ""), 
                  key=f"ui_txt_{k2}", 
                  on_change=ara_not_guncelle, args=(k2,),
                  placeholder="Literatür taraması veya öğle arası faaliyetleri...")
    st.markdown("---")

    # Blok 3: 13:15 - 14:45
    k3 = f"{selected_week}_{selected_day}_b3"
    col_t3, col_c3 = st.columns([6, 1])
    with col_t3:
        st.markdown("**13:15 - 14:45** | **Çalışma Bloğu III** [Müfredat Konusu]")
        st.info(current_tasks["13:15 - 14:45"]["is"])
    with col_c3:
        st.write("")
        chk_3 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k3, False), 
                            key=f"ui_chk_{k3}", 
                            on_change=tamamlanma_guncelle, args=(k3,))
        if st.session_state.tamamlanma_durumu.get(k3, False): completed_count += 1
        
    st.markdown("**14:45 - 15:15** | **Aktivite ve Ara Günlüğü III**")
    st.text_input("Bu ara dönemde gerçekleştirilen eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k3, ""), 
                  key=f"ui_txt_{k3}", 
                  on_change=ara_not_guncelle, args=(k3,),
                  placeholder="Veri doğrulama ve ara süreç çıktıları...")
    st.markdown("---")

    # Blok 4: 15:15 - 16:45
    k4 = f"{selected_week}_{selected_day}_b4"
    col_t4, col_c4 = st.columns([6, 1])
    with col_t4:
        st.markdown("**15:15 - 16:45** | **Çalışma Bloğu IV** [Müfredat Konusu]")
        st.info(current_tasks["15:15 - 16:45"]["is"])
    with col_c4:
        st.write("")
        chk_4 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k4, False), 
                            key=f"ui_chk_{k4}", 
                            on_change=tamamlanma_guncelle, args=(k4,))
        if st.session_state.tamamlanma_durumu.get(k4, False): completed_count += 1
        
    st.markdown("**16:45 - 18:00** | **Gün Sonu Raporlama ve Kapanış**")
    st.text_input("Gün sonu genel değerlendirmesi ve yapılan çalışmaların özeti:", 
                  value=st.session_state.ara_notlar.get(k4, ""), 
                  key=f"ui_txt_{k4}", 
                  on_change=ara_not_guncelle, args=(k4,),
                  placeholder="Elde edilen sonuçlar ve kapanış verileri...")
    st.markdown("---")
    
    # GENEL GÜNLÜK NOTLAR
    st.subheader("Genel Günlük Notlar")
    st.markdown("Gün boyunca aldığınız ek notlar, hesaplamalar ve fikirler buraya kalıcı olarak kaydedilir.")
    kgel = f"{selected_week}_{selected_day}_genel"
    st.text_area("Serbest Not Alanı:", 
                 value=st.session_state.gunluk_notlar.get(kgel, ""), 
                 key=f"ui_genel_{kgel}", 
                 height=150, 
                 on_change=genel_not_guncelle, args=(kgel,),
                 placeholder="Sistem parametreleri, hatırlatmalar veya teknik formülasyon notları...")
    st.markdown("---")
    
    # İstatistiksel Verim Hesaplama Paneli
    st.subheader("Verim Endeksi")
    efficiency_pct = int((completed_count / 4) * 100)
    st.progress(efficiency_pct / 100.0)
    st.metric(label="Günlük Görev Tamamlanma Oranı", value=f"%{efficiency_pct}")
    st.markdown("---")
    
    # Bilimsel Tarih Paneli
    st.subheader("Bilimsel ve Teknolojik Gelişmeler Tarihi")
    st.text(bilimsel_tarih[selected_day])


# === SEKME 2: MÜFREDAT DÜZENLEME ALANI ===
with tab_duzenle:
    st.subheader("Müfredat Verilerini Düzenle")
    st.markdown("İlgili saat bloğundaki akademik konuyu kalıcı olarak değiştirmek için aşağıdaki alanları güncelleyerek kaydet butonuna basınız.")
    
    with st.form("mufredat_duzenleme_formu"):
        yeni_gorevler = {}
        for time_slot, details in current_tasks.items():
            st.markdown(f"**{time_slot} | Katman: {details['kat']}**")
            yeni_icerik = st.text_area(label="Müfredat İçeriği Açıklaması:", value=details['is'], height=70, key=f"edit_{time_slot}")
            yeni_gorevler[time_slot] = {"kat": details['kat'], "is": yeni_icerik}
            st.markdown("---")
            
        kaydet_butonu = st.form_submit_button("Değişiklikleri Veritabanına İşle")
        
        if kaydet_butonu:
            st.session_state.mufredat[selected_week][selected_day] = yeni_gorevler
            verileri_veritabanina_kaydet()
            st.info("Müfredat değişiklikleri kalıcı veritabanı dosyasına başarıyla işlendi. Değişiklikleri 'Günlük Görünüm ve Takip' sekmesinden görebilirsiniz.")import streamlit as st
import json
import os

st.set_page_config(page_title="Mühendislik ve Sistem Optimizasyonu Yönetim Paneli", layout="wide")

st.title("Mühendislik ve Sistem Optimizasyonu Yönetim Paneli")
st.markdown("Metalurjik süreçler, mekanik modelleme ve endüstriyel süreç analitiği için yapılandırılmış uzun vadeli disiplin matrisi.")

DATA_FILE = "sistem_verileri.json"

# -----------------------------------------------------------------------------
# 1. VARSAYILAN MÜFREDAT VERİTABANI (Hatalar Ayıklandı)
# -----------------------------------------------------------------------------
baslangic_mufredati = {
    "Hafta 1: Atomik Boyut, Kristal Kafes ve Sınır Koşulları": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Demir-Karbon (Fe-C) denge diyagramı, ostenit-ferrit faz dönüşümleri ve BCC/FCC kafes kararlılık analizi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Mikro yüzey topografyası, Ra/Rz pürüzlülük parametreleri ve yüzey temas mekaniği (Hertzian Contact)."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Metal kesmede atomik plastik deformasyon, atomik kayma düzlemleri (slip planes) ve dislokasyon hareketleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Veri toplamaya giriş: Sensör okumaları nasıl sayısal koda dönüşür? Analog-Dijital dönüşüm temelleri."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "ITAB (Isıdan Etkilenen Bölge - HAZ) tane büyüme kinetiği ve mikroyapısal evrimi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Boyutsal tolerans zincirleri. Doğrusal En Kötü Durum (Worst-Case) yığılma analizinin matematiksel altyapısı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Talaş oluşum mekanizmaları: Kayma açısı (Shear Angle) matrisi ve kesme düzlemindeki mikroskopik gerilmeler."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "OEE (Toplam Ekipman Etkinliği) mantığı: Kullanılabilirlik, Performans ve Kalite kayıplarının felsefesi."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Sıvı metal katılaşma mekanizmaları, kaynak banyosunda dendritik büyüme ve segregasyon."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "ISO Geçme Sistemleri (Sıkı, Ara, Gevşek geçmeler) ve şaft-delik tolerans çiftlerinin mekanik sınırları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici takım geometrisi: Talaş açısı (Rake), boşluk açısı (Clearance) ve serbest yüzey aşınması mekanizmaları."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Üretim duruşlarının sınıflandırılması: Planlı vs. Plansız duruşlar ve zaman etüdü temelleri."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak metalurjisinde hidrojen gevrekleşmesi ve soğuk çatlak mekanizmalarının yayılım süreçleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Civatalı bağlantılarda ön gerilme kinetiği, tork-eksenel kuvvet ilişkisi ve mikroskopik gevşeme."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesme sıvılarının tribolojik etkileri: Sınır sürtünmesi, ısı taşınım katsayıları ve mikroyapısal termal şoklar."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Pareto Analizi: '80/20 Kuralı'nın makine arızalarına ve kalite hatalarına manuel olarak uygulanması."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Faz dönüşüm diyagramları ile dikiş geometrisi ilişkisi özet çıkarımı."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Geometrik Boyutlandırma ve Toleranslandırma (GD&T) sembolleri üzerinden teknik resim okuma pratiği."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Kesme hızı, ilerleme ve talaş derinliğinin takım ömrü üzerindeki etkisinin zihinsel modellemesi."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Geçmiş haftanın kalite ve duruş problemlerinin örnek bir Pareto grafiği ile kağıt üzerinde çizimi."}
        }
    },
    "Hafta 2: Analitik Formülasyonlar ve Fiziksel Çözümlemeler": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Karbon Eşdeğeri (CE) hesaplama formülleri ve farklı çelik alaşımlarının kaynak edilebilirlik analizi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "İstatistiksel Tolerans Yığılması: RSS (Root Sum Squares) yöntemi ve temel varyans analizi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Merchant Çemberi Diyagramı üzerinden kesme kuvvetleri (Fc, Ft, Fn, Fs) analizi ve fiziksel vektör çizimi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kayıpların Maliyeti: Hurda, rework (yeniden işleme) ve fire hesaplamalarının standart formülleri."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "CCT (Sürekli Soğuma Dönüşümü) ve TTT diyagramlarının matematiksel okuması; martenzitik kritik soğuma hızları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "DFA (Design for Assembly) prensipleri: Parça sayısını azaltma, simetri ve manuel montaj kolaylığı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Termal gradyanlar: Takım-talaş arayüzündeki sıcaklık dağılımının (ısı bölgelerinin) fiziksel modeli."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Ölçüm Sistemleri Analizi (MSA) temelleri: Tekrarlanabilirlik (Repeatability) ve Uyarlanabilirlik (Reproducibility)."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "t8/5 soğuma süresi denklemleri ve kaynak ısı girdisi (Heat Input) manuel hesaplamaları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Hücresel imalat sistemleri ve Poka-Yoke (Hata Önleme) mekanizmalarının mekanik ve basit elektriksel tasarımı."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Frezelemede kesme mekaniği: Giriş ve çıkış talaş kalınlığı, up-milling vs. down-milling kuvvet yönleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Makine bakım metrikleri: MTBF (Arızalar Arası Ortalama Süre) ve MTTR (Tamir İçin Ortalama Süre) matematiği."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Ön ısıtma (Preheating) ve pasolar arası sıcaklık (Interpass Temperature) hesaplama standartları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Montaj hatlarında hat dengeleme (Line Balancing) matematiği: Çevrim süresi (Cycle Time) ve dengeleme kayıpları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Taylor takım ömrü denkleminin (V*T^n = C) çıkarımı ve kesme hızıyla ters orantı ilişkisinin analizi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kalite Kontrol 7 Temel Aracı: Sebep-Sonuç (Kılçık) Diyagramı ve Kontrol Çizelgeleri mantığı."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Soğuma hızı formülleri ile sertlik profili tahminlerinin vaka üzerinden karşılaştırılması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Bir montaj hattının dengelenmesi senaryosu üzerine kağıt üstünde zaman ve iş istasyonu planlaması."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Merchant denklemleri kullanılarak spesifik bir malzemenin kesme enerjisinin hesaplanması."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Haftanın matematiksel formüllerinin ve metriklerinin tek bir formül kağıdında toparlanması."}
        }
    },
    "Hafta 3: Makroskobik Termodinamik ve İstatistiksel Süreçler": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak termodinamiği: Isı iletim mekanizmaları (Fourier kanunu) ve kaynak banyosunda ısı transfer katsayıları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Kinematik kısıtlamalar ve Serbestlik Dereceleri (Degrees of Freedom - DoF). Parçaların montaj sırasındaki statik analizi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici takım aşınma tipleri: Adhezyon, Difüzyon ve Oksidasyon mekanizmalarının kimyasal/fiziksel temelleri."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "İstatistiksel Proses Kontrole (İPK/SPC) Giriş: Olasılık dağılımları ve normal eğrinin (Çan Eğrisi) üretime yansıması."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kalıntı gerilmelerin (Residual Stress) fiziksel oluşumu: Termal genleşme, daralma ve distorsiyon (çarpılma) tipleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Sürtünme mekaniği: Statik ve kinetik sürtünmenin montaj kuvvetlerine etkisi, presle geçme tolerans hesapları."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "İşlenebilirlik (Machinability) kriterleri. Malzeme sertliği, sünekliği ve alaşım elementlerinin işlenebilirliğe etkisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Varyans ve Standart Sapma: Üretimdeki boyutsal veya ağırlık sapmalarının matematiksel olarak ifade edilmesi."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Çok pasolu kaynaklarda pasolar arası termal etkileşim; temperleme (menevişleme) etkisinin fiziksel incelenmesi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Ergonomi ve Zaman Etüdü Temelleri: MTM (Metot Zaman Ölçümü) ve manuel montajda hareket ekonomisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Tırıltı (Chatter) titreşimlerinin fiziği: Kendi kendini uyaran titreşimler ve sistemin doğal frekansı ilişkisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kontrol Grafikleri Tasarımı: X-Bar ve R haritalarının yapısı. Alt/Üst kontrol limitlerinin (UCL/LCL) manuel hesabı."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Gazaltı kaynak (MIG/MAG) ark fiziği: Damla transfer modları (Kısa devre, sprey, küresel) ve akım/voltaj ilişkisi."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Darboğaz (Bottleneck) teorisi temel kavramları. Bir montaj hattında darboğaz noktasının kapasiteye matematiksel etkisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Yüzey Bütünlüğü (Surface Integrity): Talaşlı imalatın yüzey altında bıraktığı mikroyapısal hasar ve artık gerilmeler."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Süreç Yeterlilik İndeksleri: Cp ve Cpk nedir? Üretim hattının belirlenen toleranslar içinde kalma kapasitesinin hesabı."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Farklı kaynak distorsiyon senaryoları için önleyici mekanik tedbirlerin tasarlanması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Verilen basit bir montaj hücresi için zaman analizi ve darboğaz tespit pratiği."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "İşlenebilirlik ve yüzey pürüzlülüğü arasında parametrelere dayalı karşılaştırma vaka çalışması."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Basit bir veri setinden (ör: 20 ölçüm) kağıt üzerinde X-Bar kontrol grafiği ve Cpk değeri çıkarma pratiği."}
        }
    },
    "Hafta 4: Karakterizasyon, Süreç Kontrol ve Standartlar": {
        "Pazartesi": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Tahribatsız Muayene (NDT) Yöntemleri: Ultrasonik, Röntgen (Radyografik), Manyetik Parçacık ve Penetrant fiziksel prensipleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Kılavuzlar ve mastarlar (Jig & Fixtures): Parça sabitleme ekipmanlarının tasarımında altı nokta (3-2-1) konumlama prensibi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kesici Takım Malzemeleri: Karbür, Cermet, CBN ve Elmas takımların fiziksel özellikleri ve sıcak sertlik (Hot Hardness) kavramı."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Altı Sigma (6 Sigma) felsefesine giriş: DMAIC (Tanımla, Ölç, Analiz Et, İyileştir, Kontrol Et) döngüsünün adımları."}
        },
        "Salı": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Tahribatlı Testler: Kaynaklı numunelerde Çekme (Tensile), Eğme (Bending) ve Çentik Darbe (Charpy) testlerinin kırılma mekaniği."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Yalın Üretime Giriş: Kanban (Çekme) sistemi, 5S ve JIT (Tam Zamanında Üretim) kavramlarının malzeme akışına etkisi."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Kaplama Teknolojileri: CVD (Kimyasal Buhar Biriktirme) ve PVD (Fiziksel Buhar Biriktirme) yöntemleri ile takım ömrü artışı."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Hata Türleri ve Etkileri Analizi (FMEA) Giriş: Şiddet, Olasılık, Saptanabilirlik ve Risk Öncelik Sayısı (RÖS) hesaplaması."}
        },
        "Çarşamba": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "WPS (Kaynak Prosedür Şartnamesi) ve PQR (Prosedür Onay Kaydı) standart dokümanlarının okunması ve parametre sınırları."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "Değer Akış Haritalama (Value Stream Mapping - VSM): Süreçteki katma değerli ve katma değersiz işlemlerin ayrıştırılması."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "Makroskopik İlerleme İzleri (Feed Marks): Kinematik pürüzlülük hesaplaması (Rt = f^2 / 8r) ve yüzey geometrisi."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Makine bakım stratejileri: Reaktif, Önleyici (Preventive) ve Kestirimci (Predictive) bakım arasındaki kavramsal farklar."}
        },
        "Perşembe": {
            "08:15 - 09:45": {"kat": "Kaynak", "is": "Kaynak hataları ve NDT bulguları eşleştirmesi: Gözenek (Porosity), Curuf sıkışması ve yetersiz nüfuziyetin radyografik izleri."},
            "10:15 - 11:45": {"kat": "Montaj", "is": "SMED (Tekli Dakikalarda Kalıp Değişimi) tekniği: İç ayarlar ile dış ayarların ayrılması ve hazırlık (setup) süresinin azaltılması."},
            "13:15 - 14:45": {"kat": "Talaşlı İmalat", "is": "İleri işleme metotlarına genel bakış: EDM (Erozyon), Lazer Kesim ve Su Jeti teknolojilerinin temel fizik kanunları."},
            "15:15 - 16:45": {"kat": "Veri ve Kontrol", "is": "Kök Neden Analizi (Root Cause Analysis): '5 Neden' (5 Whys) tekniği ile kronik üretim hatalarının derinleşmesi."}
        },
        "Cuma": {
            "08:15 - 09:45": {"kat": "Haftalık Tekrar", "is": "Bütünsel Değerlendirme: Bir üretim parçasının tahribatlı ve tahribatsız test planlamasının yapılması."},
            "10:15 - 11:45": {"kat": "Haftalık Tekrar", "is": "Bütünsel Değerlendirme: Sistematik bir hata senaryosuna FMEA tablosu hazırlayıp RÖS değerlerini belirleme."},
            "13:15 - 14:45": {"kat": "Haftalık Tekrar", "is": "Takım malzemesi, kaplama ve ilerleme hızının yüzey pürüzlülüğüne toplam etkisinin analizi."},
            "15:15 - 16:45": {"kat": "Haftalık Tekrar", "is": "Son 4 haftanın özeti: Atomik yapıdan başlayan kalite ve mekanik sürecinin sistem standartlarına (WPS, FMEA) nasıl dönüştüğünün raporlanması."}
        }
    }
}

bilimsel_tarih = {
    "Pazartesi": "15 Nisan 1752 - Benjamin Franklin, uçurtma deneyi ile yıldırımın elektriksel yapısını kanıtladı ve paratoner (yıldırımsavar) sistemlerinin mekanik gelişimine temel oluşturdu.",
    "Salı": "12 Kasım 1903 - Lebaudy kardeşler, kontrollü ilk başarılı zeplin uçuşunu gerçekleştirerek aerodinamik sevk ve itki sistemleri tasarımında yeni bir dönem başlattı.",
    "Çarşamba": "17 Aralık 1903 - Wright Kardeşler, ilk motorlu ve kontrollü aerodinamik uçuşu gerçekleştirerek modern havacılık mühendisliğinin miladını yazdı.",
    "Perşembe": "10 Mart 1876 - Alexander Graham Bell, ilk başarılı telefon görüşmesini tamamlayarak elektro-mekanik sinyal iletimi mimarisini kurdu.",
    "Cuma": "2 Aralık 1942 - Enrico Fermi liderliğindeki mühendislik heyeti, Chicago Pile-1 reaktöründe ilk yapay ve kontrollü nükleer zincirleme reaksiyonu gerçekleştirerek nükleer enerji mühendisliği çağını başlattı."
}

# -----------------------------------------------------------------------------
# 2. KALICI DOSYA TABANLI VERİ YÖNETİM FONKSİYONLARI
# -----------------------------------------------------------------------------
def verileri_veritabanindan_yukle():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "mufredat": baslangic_mufredati,
        "ara_notlar": {},
        "gunluk_notlar": {},
        "tamamlanma_durumu": {}
    }

def verileri_veritabanina_kaydet():
    veri_yapisi = {
        "mufredat": st.session_state.mufredat,
        "ara_notlar": st.session_state.ara_notlar,
        "gunluk_notlar": st.session_state.gunluk_notlar,
        "tamamlanma_durumu": st.session_state.tamamlanma_durumu
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(veri_yapisi, f, ensure_ascii=False, indent=4)

# Session State Hafıza Başlatma
if "veriler_yuklendi" not in st.session_state:
    kayitli_veriler = verileri_veritabanindan_yukle()
    st.session_state.mufredat = kayitli_veriler.get("mufredat", baslangic_mufredati)
    st.session_state.ara_notlar = kayitli_veriler.get("ara_notlar", {})
    st.session_state.gunluk_notlar = kayitli_veriler.get("gunluk_notlar", {})
    st.session_state.tamamlanma_durumu = kayitli_veriler.get("tamamlanma_durumu", {})
    st.session_state.veriler_yuklendi = True

# -----------------------------------------------------------------------------
# 3. ANLIK DEĞİŞİKLİK TETİKLEYİCİLERİ (CALLBACKS)
# -----------------------------------------------------------------------------
def tamamlanma_guncelle(anahtar):
    st.session_state.tamamlanma_durumu[anahtar] = st.session_state[f"ui_chk_{anahtar}"]
    verileri_veritabanina_kaydet()

def ara_not_guncelle(anahtar):
    st.session_state.ara_notlar[anahtar] = st.session_state[f"ui_txt_{anahtar}"]
    verileri_veritabanina_kaydet()

def genel_not_guncelle(anahtar):
    st.session_state.gunluk_notlar[anahtar] = st.session_state[f"ui_genel_{anahtar}"]
    verileri_veritabanina_kaydet()

# -----------------------------------------------------------------------------
# 4. SOL MENÜ SEÇİMLERİ
# -----------------------------------------------------------------------------
st.sidebar.header("Parametre Seçimleri")
selected_week = st.sidebar.selectbox("Haftalık Faz:", list(st.session_state.mufredat.keys()))
days = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
selected_day = st.sidebar.selectbox("Gün:", days)

st.header(f"{selected_day} | {selected_week.split(':')[0]}")
st.markdown("---")

current_tasks = st.session_state.mufredat[selected_week][selected_day]

# -----------------------------------------------------------------------------
# 5. ANA EKRAN SEKMELERİ
# -----------------------------------------------------------------------------
tab_gorunum, tab_duzenle = st.tabs(["Günlük Görünüm ve Takip", "Müfredat Düzenleme Alanı"])

# === SEKME 1: GÜNLÜK GÖRÜNÜM, KALICI ARA RAPORLAR VE GÜNLÜK NOTLAR ===
with tab_gorunum:
    completed_count = 0
    
    # Blok 1: 08:15 - 09:45
    k1 = f"{selected_week}_{selected_day}_b1"
    col_t1, col_c1 = st.columns([6, 1])
    with col_t1:
        st.markdown("**08:15 - 09:45** | **Çalışma Bloğu I** [Müfredat Konusu]")
        st.info(current_tasks["08:15 - 09:45"]["is"])
    with col_c1:
        st.write("")
        chk_1 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k1, False), 
                            key=f"ui_chk_{k1}", 
                            on_change=tamamlanma_guncelle, args=(k1,))
        if st.session_state.tamamlanma_durumu.get(k1, False): completed_count += 1
        
    st.markdown("**09:45 - 10:15** | **Aktivite ve Ara Günlüğü I**")
    st.text_input("Bu ara dönemde gerçekleştirilen eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k1, ""), 
                  key=f"ui_txt_{k1}", 
                  on_change=ara_not_guncelle, args=(k1,),
                  placeholder="Gerçekleştirilen teknik adımları giriniz...")
    st.markdown("---")

    # Blok 2: 10:15 - 11:45
    k2 = f"{selected_week}_{selected_day}_b2"
    col_t2, col_c2 = st.columns([6, 1])
    with col_t2:
        st.markdown("**10:15 - 11:45** | **Çalışma Bloğu II** [Müfredat Konusu]")
        st.info(current_tasks["10:15 - 11:45"]["is"])
    with col_c2:
        st.write("")
        chk_2 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k2, False), 
                            key=f"ui_chk_{k2}", 
                            on_change=tamamlanma_guncelle, args=(k2,))
        if st.session_state.tamamlanma_durumu.get(k2, False): completed_count += 1
        
    st.markdown("**11:45 - 13:15** | **Öğle Arası ve Aktivite Günlüğü II**")
    st.text_input("Öğle arası periyodundaki eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k2, ""), 
                  key=f"ui_txt_{k2}", 
                  on_change=ara_not_guncelle, args=(k2,),
                  placeholder="Literatür taraması veya öğle arası faaliyetleri...")
    st.markdown("---")

    # Blok 3: 13:15 - 14:45
    k3 = f"{selected_week}_{selected_day}_b3"
    col_t3, col_c3 = st.columns([6, 1])
    with col_t3:
        st.markdown("**13:15 - 14:45** | **Çalışma Bloğu III** [Müfredat Konusu]")
        st.info(current_tasks["13:15 - 14:45"]["is"])
    with col_c3:
        st.write("")
        chk_3 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k3, False), 
                            key=f"ui_chk_{k3}", 
                            on_change=tamamlanma_guncelle, args=(k3,))
        if st.session_state.tamamlanma_durumu.get(k3, False): completed_count += 1
        
    st.markdown("**14:45 - 15:15** | **Aktivite ve Ara Günlüğü III**")
    st.text_input("Bu ara dönemde gerçekleştirilen eylemler / notlar:", 
                  value=st.session_state.ara_notlar.get(k3, ""), 
                  key=f"ui_txt_{k3}", 
                  on_change=ara_not_guncelle, args=(k3,),
                  placeholder="Veri doğrulama ve ara süreç çıktıları...")
    st.markdown("---")

    # Blok 4: 15:15 - 16:45
    k4 = f"{selected_week}_{selected_day}_b4"
    col_t4, col_c4 = st.columns([6, 1])
    with col_t4:
        st.markdown("**15:15 - 16:45** | **Çalışma Bloğu IV** [Müfredat Konusu]")
        st.info(current_tasks["15:15 - 16:45"]["is"])
    with col_c4:
        st.write("")
        chk_4 = st.checkbox("Tamamlandı", 
                            value=st.session_state.tamamlanma_durumu.get(k4, False), 
                            key=f"ui_chk_{k4}", 
                            on_change=tamamlanma_guncelle, args=(k4,))
        if st.session_state.tamamlanma_durumu.get(k4, False): completed_count += 1
        
    st.markdown("**16:45 - 18:00** | **Gün Sonu Raporlama ve Kapanış**")
    st.text_input("Gün sonu genel değerlendirmesi ve yapılan çalışmaların özeti:", 
                  value=st.session_state.ara_notlar.get(k4, ""), 
                  key=f"ui_txt_{k4}", 
                  on_change=ara_not_guncelle, args=(k4,),
                  placeholder="Elde edilen sonuçlar ve kapanış verileri...")
    st.markdown("---")
    
    # GENEL GÜNLÜK NOTLAR
    st.subheader("Genel Günlük Notlar")
    st.markdown("Gün boyunca aldığınız ek notlar, hesaplamalar ve fikirler buraya kalıcı olarak kaydedilir.")
    kgel = f"{selected_week}_{selected_day}_genel"
    st.text_area("Serbest Not Alanı:", 
                 value=st.session_state.gunluk_notlar.get(kgel, ""), 
                 key=f"ui_genel_{kgel}", 
                 height=150, 
                 on_change=genel_not_guncelle, args=(kgel,),
                 placeholder="Sistem parametreleri, hatırlatmalar veya teknik formülasyon notları...")
    st.markdown("---")
    
    # İstatistiksel Verim Hesaplama Paneli
    st.subheader("Verim Endeksi")
    efficiency_pct = int((completed_count / 4) * 100)
    st.progress(efficiency_pct / 100.0)
    st.metric(label="Günlük Görev Tamamlanma Oranı", value=f"%{efficiency_pct}")
    st.markdown("---")
    
    # Bilimsel Tarih Paneli
    st.subheader("Bilimsel ve Teknolojik Gelişmeler Tarihi")
    st.text(bilimsel_tarih[selected_day])


# === SEKME 2: MÜFREDAT DÜZENLEME ALANI ===
with tab_duzenle:
    st.subheader("Müfredat Verilerini Düzenle")
    st.markdown("İlgili saat bloğundaki akademik konuyu kalıcı olarak değiştirmek için aşağıdaki alanları güncelleyerek kaydet butonuna basınız.")
    
    with st.form("mufredat_duzenleme_formu"):
        yeni_gorevler = {}
        for time_slot, details in current_tasks.items():
            st.markdown(f"**{time_slot} | Katman: {details['kat']}**")
            yeni_icerik = st.text_area(label="Müfredat İçeriği Açıklaması:", value=details['is'], height=70, key=f"edit_{time_slot}")
            yeni_gorevler[time_slot] = {"kat": details['kat'], "is": yeni_icerik}
            st.markdown("---")
            
        kaydet_butonu = st.form_submit_button("Değişiklikleri Veritabanına İşle")
        
        if kaydet_butonu:
            st.session_state.mufredat[selected_week][selected_day] = yeni_gorevler
            verileri_veritabanina_kaydet()
            st.info("Müfredat değişiklikleri kalıcı veritabanı dosyasına başarıyla işlendi. Değişiklikleri 'Günlük Görünüm ve Takip' sekmesinden görebilirsiniz.")
