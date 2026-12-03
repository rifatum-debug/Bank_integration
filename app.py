import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Banka Entegrasyonunda Yapay Zeka · SAP FI",
    page_icon="🏦",
    layout="wide",
)

st.markdown(
    """
    <style>
    .top-banner {
        background: linear-gradient(90deg, #3ED3C4 0%, #26A69A 100%);
        padding: 14px 24px;
        border-radius: 8px;
        color: #0B1F2A;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin-bottom: 18px;
    }
    .slide-tag {
        color: #167C74;
        font-size: 0.85rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 2px;
    }
    .flow-box {
        background-color: #F4FBFB;
        border-left: 5px solid #2EC4B6;
        padding: 16px;
        border-radius: 6px;
        min-height: 120px;
    }
    .footer-note {
        color: #5C6F7B;
        font-size: 0.85rem;
        margin-top: 24px;
        border-top: 1px solid #E2ECEC;
        padding-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

SLIDE_TITLES = [
    "1 · Kapak: Banka Entegrasyonunda Yapay Zeka",
    "2 · Mevcut Akış: XML request/response deseni",
    "3 · Örnek Desen: Request XML örneği",
    "4 · Örnek Desen: Response XML örneği",
    "5 · Yapay Zeka Üç Noktada Devreye Girer",
    "6 · Request Öncesi: Mesaj Doğrulama",
    "7 · Response Sonrası: Cevabı Yorumlama",
    "8 · Rapor Görünümü: Günlük Entegrasyon Özeti",
    "9 · Rapor Görünümü: Ret Nedenleri",
    "10 · Mutabakat Görünümü: Ekstre İşleme ve Mutabakat",
    "11 · Mutabakat Görünümü: Ekstre Eşleştirme",
    "12 · Mutabakat Görünümü: Açık Kalemler ve Öneriler",
    "13 · Mutabakat Görünümü: Ekran Taslağı (FEBA Benzeri)",
    "14 · SAP Veri Modeli: Tablo Haritası",
    "15 · SAP Veri Modeli: Ödeme (Request Alanlarının Kaynağı)",
    "16 · SAP Veri Modeli: Ekstre (Mutabakat Alanlarının Kaynağı)",
    "17 · SAP Veri Modeli: Belge ve Ana Veri (Eşleştirme Hedefleri)",
    "18 · Geliştirme ve Test Sürecinde Destek",
    "19 · Riskler ve Kontrol Noktaları",
    "20 · Başlangıç İçin Üç Adım",
]

if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

def go_prev():
    if st.session_state.slide_idx > 0:
        st.session_state.slide_idx -= 1

def go_next():
    if st.session_state.slide_idx < len(SLIDE_TITLES) - 1:
        st.session_state.slide_idx += 1

with st.sidebar:
    st.markdown("### 🏦 SAP FI · Banka Entegrasyonu")
    st.caption("Banka Entegrasyonunda Yapay Zeka")
    st.divider()

    selected = st.selectbox(
        "Slayta Git:",
        options=range(len(SLIDE_TITLES)),
        format_func=lambda i: SLIDE_TITLES[i],
        key="slide_idx",
    )

    c_prev, c_next = st.columns(2)
    c_prev.button("◀ Önceki", on_click=go_prev, disabled=(st.session_state.slide_idx == 0), use_container_width=True)
    c_next.button("Sonraki ▶", on_click=go_next, disabled=(st.session_state.slide_idx == len(SLIDE_TITLES) - 1), use_container_width=True)

    st.progress((st.session_state.slide_idx + 1) / len(SLIDE_TITLES))
    st.caption(f"Slayt {st.session_state.slide_idx + 1} / {len(SLIDE_TITLES)} · Kasım 2026")

idx = st.session_state.slide_idx

if idx > 0:
    st.markdown(f'<div class="top-banner">Banka Entegrasyonunda Yapay Zeka &nbsp;|&nbsp; Slayt {idx + 1} / 20</div>', unsafe_allow_html=True)

if idx == 0:
    st.markdown('<div class="top-banner">SAP FI · BANKA ENTEGRASYONU</div>', unsafe_allow_html=True)
    st.title("Banka Entegrasyonunda Yapay Zeka")
    st.subheader("XML tabanlı request/response deseninde pratik kullanım alanları")
    st.write("")
    c1, c2, c3, c4 = st.columns(4)
    c1.info("**SAP FI**")
    c2.info("**⬇ Request XML**")
    c3.info("**⬇ Banka**")
    c4.info("**⬇ Response XML**")
    st.markdown('<div class="footer-note">Kasım 2026</div>', unsafe_allow_html=True)

elif idx == 1:
    st.markdown('<div class="slide-tag">MEVCUT AKIŞ</div>', unsafe_allow_html=True)
    st.header("XML request/response deseni")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="flow-box"><h4>1. SAP FI</h4><p>Ödeme veya ekstre talebi hazırlanır</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h4>2. Request XML ➡</h4><p>Mesaj bankaya gönderilir<br><b>Önce kontrol</b></p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="flow-box"><h4>3. Banka ➡</h4><p>Talep işlenir</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="flow-box"><h4>4. Response XML ➡ SAP FI</h4><p>Sonuç ve hata bilgisi döner<br><b>Sonra yorum</b> · Belge ve mutabakat güncellenir</p></div>', unsafe_allow_html=True)

    st.info("Yapay zeka bu akışın yerine geçmez; çevresinde çalışır: göndermeden önce, cevap geldikten sonra ve geliştirme sırasında.")

elif idx == 2:
    st.markdown('<div class="slide-tag">ÖRNEK DESEN</div>', unsafe_allow_html=True)
    st.header("Request XML örneği")

    col_code, col_desc = st.columns([1.3, 1])
    with col_code:
        st.code(
            """<PaymentRequest>
  <Header>
    <MessageId>REQ-20261130-0001</MessageId>
  </Header>
  <Payment>
    <Reference>PAY-1000012</Reference>
    <Amount currency="TRY">10000.00</Amount>
    <ValueDate>2026-12-01</ValueDate>
    <Creditor>
      <Name>Örnek Tedarik A</Name>
      <Iban>TR00 0000 0000 0000 0000 0000 00</Iban>
    </Creditor>
  </Payment>
</PaymentRequest>""",
            language="xml",
        )
    with col_desc:
        st.subheader("Yapay zekanın göndermeden önce kontrol ettikleri")
        st.markdown(
            """
            - Referans daha önce gönderilmiş mi
            - IBAN biçimi ve kontrol hanesi
            - Tutar, para birimi ve valör tarihi
            - Zorunlu alanlar ve şema sürümü
            """
        )

    st.markdown('<div class="footer-note">Genel örnek yapıdır; alan adları bankaya göre değişir. Tüm değerler uydurmadır.</div>', unsafe_allow_html=True)

elif idx == 3:
    st.markdown('<div class="slide-tag">ÖRNEK DESEN</div>', unsafe_allow_html=True)
    st.header("Response XML örneği")

    col_code, col_desc = st.columns([1.3, 1])
    with col_code:
        st.code(
            """<PaymentResponse>
  <Header>
    <MessageId>RSP-20261130-0001</MessageId>
    <RequestId>REQ-20261130-0001</RequestId>
    <ProcessedAt>2026-11-30T09:15:04</ProcessedAt>
  </Header>
  <Result>
    <Reference>PAY-1000012</Reference>
    <Status>REJECTED</Status>
    <ReasonCode>ACC01</ReasonCode>
    <ReasonText>Invalid account</ReasonText>
  </Result>
</PaymentResponse>""",
            language="xml",
        )
    with col_desc:
        st.subheader("Yapay zekanın yorumladığı alanlar")
        st.markdown(
            """
            - `RequestId` ile SAP ödemesini eşleştir
            - `Status` ve `ReasonCode` değerini oku
            - Ret nedenini sade dille açıkla
            - SAP’de yapılacak aksiyonu öner
            """
        )

    st.markdown('<div class="footer-note">Vurgulanan satırlar yorumlanan alanlardır. Kodlar ve değerler örnektir; bankanızın kod listesine göre uyarlayın.</div>', unsafe_allow_html=True)

elif idx == 4:
    st.markdown('<div class="slide-tag">YAPAY ZEKA</div>', unsafe_allow_html=True)
    st.header("Yapay zeka üç noktada devreye girer")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="flow-box"><h3>✔ Request öncesi</h3><p>Mesajı bankaya göndermeden önce kontrol etmek</p><p><b>Örnek:</b> IBAN ve tutar doğrulaması</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h3>🔍 Response sonrası</h3><p>Dönen cevabı yorumlayıp aksiyona çevirmek</p><p><b>Örnek:</b> Ret nedeni açıklaması</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="flow-box"><h3>&lt;/&gt; Geliştirme ve destek</h3><p>Mapping, test ve hata analizinde hız kazanmak</p><p><b>Örnek:</b> Alan eşleştirme taslağı</p></div>', unsafe_allow_html=True)

elif idx == 5:
    st.markdown('<div class="slide-tag">YAPAY ZEKA · REQUEST</div>', unsafe_allow_html=True)
    st.header("Request öncesi: mesaj doğrulama")

    df = pd.DataFrame(
        [
            {"Kontrol": "IBAN ve kontrol hanesi", "Neden önemli": "Hatalı hesap kaynaklı retleri önler"},
            {"Kontrol": "Zorunlu alanlar", "Neden önemli": "Eksik alanları gönderimden önce yakalar"},
            {"Kontrol": "Tutar toplamı", "Neden önemli": "Satır ve başlık toplamının tutmasını sağlar"},
            {"Kontrol": "Karakter seti", "Neden önemli": "Türkçe karakter sorunlarını önler"},
            {"Kontrol": "Para birimi ve tarih", "Neden önemli": "Hatalı valör ve para birimi hatalarını azaltır"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">Bu kontroller kural olarak da kodlanabilir. Yapay zeka, kuralların çıkarılmasında ve istisnaların yorumlanmasında yardımcı olur.</div>', unsafe_allow_html=True)

elif idx == 6:
    st.markdown('<div class="slide-tag">YAPAY ZEKA · RESPONSE</div>', unsafe_allow_html=True)
    st.header("Response sonrası: cevabı yorumlama")

    df = pd.DataFrame(
        [
            {"Bankadan dönen durum": "Hesap bilgisi geçersiz", "Olası neden": "İş ortağı ana verisinde IBAN hatası", "Önerilen aksiyon": "Banka ana verisini düzelt, yeniden gönder"},
            {"Bankadan dönen durum": "Tarih reddedildi", "Olası neden": "Valör tarihi iş gününe denk gelmiyor", "Önerilen aksiyon": "Ödeme tarihini kontrol et"},
            {"Bankadan dönen durum": "Mükerrer talep", "Olası neden": "Aynı referans iki kez gönderilmiş", "Önerilen aksiyon": "Referans mantığını ve durum kaydını incele"},
            {"Bankadan dönen durum": "Yetersiz bakiye", "Olası neden": "Hesapta yeterli fon yok", "Önerilen aksiyon": "Hazine ekibini bilgilendir"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">Örnek senaryolardır; gerçek hata kodları ve anlamları bankaya göre değişir. Yapay zeka kodu ve açıklamayı okuyup SAP tarafındaki aksiyona çevirir.</div>', unsafe_allow_html=True)

elif idx == 7:
    st.markdown('<div class="slide-tag">RAPOR GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Günlük entegrasyon özeti")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Gönderilen talep", "248")
    m2.metric("Başarılı", "231")
    m3.metric("Reddedilen", "9")
    m4.metric("Yanıt bekleyen", "8")

    st.write("")
    df = pd.DataFrame(
        [
            {"Ödeme no": "1000012", "İş ortağı": "Örnek Tedarik A", "Banka durumu": "Hesap bilgisi geçersiz", "Yapay zeka notu": "IBAN hatalı; ana veriyi düzelt"},
            {"Ödeme no": "1000047", "İş ortağı": "Örnek Tedarik B", "Banka durumu": "Tarih reddedildi", "Yapay zeka notu": "Valör tatil gününe denk geliyor"},
            {"Ödeme no": "1000051", "İş ortağı": "Örnek Tedarik C", "Banka durumu": "Mükerrer talep", "Yapay zeka notu": "Aynı referans iki kez gönderilmiş"},
            {"Ödeme no": "1000063", "İş ortağı": "Örnek Tedarik D", "Banka durumu": "Yetersiz bakiye", "Yapay zeka notu": "Hazine ekibine bildir"},
        ]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown('<div class="footer-note">Tüm veriler anonim örnektir; gerçek rapor SAP’deki request ve response kayıtlarından beslenir.</div>', unsafe_allow_html=True)

elif idx == 8:
    st.markdown('<div class="slide-tag">RAPOR GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Ret nedenleri")

    c1, c2 = st.columns([1.2, 1])
    with c1:
        df_ret = pd.DataFrame(
            {
                "Ret nedeni": ["Hesap bilgisi geçersiz", "Tarih reddedildi", "Mükerrer talep", "Yetersiz bakiye"],
                "Talep": [4, 2, 2, 1],
            }
        )
        st.bar_chart(df_ret.set_index("Ret nedeni"))
        st.table(df_ret)
    with c2:
        st.subheader("Yapay zeka özeti")
        st.success(
            """
            - **9 reddin 4’ü** hesap bilgisi kaynaklı.
            - Request öncesine **IBAN kontrolü** eklenebilir.
            - Tarih retleri için **iş günü kontrolü** önerilir.
            """
        )

elif idx == 9:
    st.markdown('<div class="slide-tag">MUTABAKAT GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Ekstre işleme ve mutabakat")

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Ekstre açıklaması (anonim örnek)")
        st.code("FATURA 4900012345 ABC TEDARIK", language="text")
        st.subheader("Çıkarılan alanlar")
        st.info("**Fatura no:** `4900012345`\n\n**İş ortağı:** `ABC Tedarik`")
    with c2:
        st.subheader("Yapay Zeka Katkısı")
        st.markdown(
            """
            - Açıklama metninden fatura ve iş ortağı referansını çıkarır
            - Eşleşmeyen kalemler için arama dizesi kuralı önerir
            - Çift ödeme ve olağandışı tutarları işaretler
            """
        )

elif idx == 10:
    st.markdown('<div class="slide-tag">MUTABAKAT GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Ekstre eşleştirme")

    m1, m2, m3 = st.columns(3)
    m1.metric("Otomatik eşleşti", "2")
    m2.metric("İnceleme gerekli", "1")
    m3.metric("Eşleşmedi", "1")

    df = pd.DataFrame(
        [
            {"Ekstre açıklaması": "FATURA 4900012345 ABC TEDARIK", "Eşleşen belge": "1900004521", "Güven": "Yüksek", "Durum": "Otomatik eşleşti"},
            {"Ekstre açıklaması": "ODEME 4900012377", "Eşleşen belge": "1900004533", "Güven": "Yüksek", "Durum": "Otomatik eşleşti"},
            {"Ekstre açıklaması": "HAVALE XYZ LTD KASIM", "Eşleşen belge": "1900004602", "Güven": "Orta", "Durum": "İnceleme gerekli"},
            {"Ekstre açıklaması": "EFT AÇIKLAMASIZ", "Eşleşen belge": "Yok", "Güven": "Düşük", "Durum": "Eşleşmedi"},
        ]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown('<div class="footer-note">Örnek veri. Güven düzeyine göre kalemler otomatik kapanır ya da incelemeye gider.</div>', unsafe_allow_html=True)

elif idx == 11:
    st.markdown('<div class="slide-tag">MUTABAKAT GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Açık kalemler ve öneriler")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="flow-box"><h4>Kısmi ödeme</h4><p>Ekstre 9.500 TL, fatura 10.000 TL</p><p><b>Öneri:</b> Kısmi ödeme olarak kaydet, kalan tutarı açık bırak</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h4>Banka masrafı</h4><p>Ekstrede masraf satırı var, SAP’de karşılığı yok</p><p><b>Öneri:</b> Banka masrafları hesabına kaydet</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="flow-box"><h4>Toplu ödeme</h4><p>Tek ödeme iki faturayı kapatıyor</p><p><b>Öneri:</b> İki kalemi birlikte eşleştir</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="footer-note">Eşleştirmeyi yapay zeka önerir, kaydı muhasebe uzmanı onaylar.</div>', unsafe_allow_html=True)

elif idx == 12:
    st.markdown('<div class="slide-tag">MUTABAKAT GÖRÜNÜMÜ</div>', unsafe_allow_html=True)
    st.header("Ekran taslağı (FEBA benzeri)")
    st.subheader("Ekstre kalemleri · Kasım 2026")

    items = [
        {"Açıklama": "FATURA 4900012345", "Tutar (TL)": "10.000,00", "Durum": "Otomatik eşleşti", "Öneri": "Fatura 1900004521 ile tam eşleşme (güven: yüksek)", "Fark": "0,00 TL"},
        {"Açıklama": "ODEME 4900012377", "Tutar (TL)": "4.250,00", "Durum": "Otomatik eşleşti", "Öneri": "Fatura 1900004533 ile tam eşleşme (güven: yüksek)", "Fark": "0,00 TL"},
        {"Açıklama": "HAVALE XYZ LTD", "Tutar (TL)": "9.500,00", "Durum": "İnceleme gerekli", "Öneri": "Fatura 1900004602 ile kısmi eşleşme (güven: orta)", "Fark": "500,00 TL"},
        {"Açıklama": "EFT AÇIKLAMASIZ", "Tutar (TL)": "1.200,00", "Durum": "Eşleşmedi", "Öneri": "Eşleşen açık kalem bulunamadı (güven: düşük)", "Fark": "1.200,00 TL"},
    ]

    col_tbl, col_det = st.columns([1.3, 1])
    with col_tbl:
        st.dataframe(pd.DataFrame(items)[["Açıklama", "Tutar (TL)", "Durum"]], use_container_width=True, hide_index=True)
        secili_idx = st.selectbox(
            "İncelemek için satır seçin:",
            options=range(len(items)),
            index=2,
            format_func=lambda i: f"{items[i]['Açıklama']} ({items[i]['Tutar (TL)']} TL)",
        )
    with col_det:
        secili = items[secili_idx]
        st.info(
            f"**Seçili satır:** {secili['Açıklama']}\n\n"
            f"**Tutar:** {secili['Tutar (TL)']} TL\n\n"
            f"**Yapay zeka önerisi:** {secili['Öneri']}\n\n"
            f"**Fark:** {secili['Fark']}"
        )
        b1, b2 = st.columns(2)
        if b1.button("Onayla", type="primary", use_container_width=True):
            st.toast(f"{secili['Açıklama']} önerisi onaylandı (simülasyon).")
        if b2.button("Düzenle", use_container_width=True):
            st.toast(f"{secili['Açıklama']} düzenleme moduna alındı (simülasyon).")

    st.markdown('<div class="footer-note">Taslak ekrandır; gerçek SAP ekranı değildir. Alanlar ve değerler örnektir.</div>', unsafe_allow_html=True)

elif idx == 13:
    st.markdown('<div class="slide-tag">SAP VERİ MODELİ</div>', unsafe_allow_html=True)
    st.header("Tablo haritası")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="flow-box"><h4>👥 Ana veri</h4><p><code>LFA1 · LFB1</code><br><code>LFBK · TIBAN</code><br><code>BNKA · T012K</code></p><p>Satıcı, banka ve house bank kayıtları</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h4>▶ Ödeme programı</h4><p><code>REGUV</code><br><code>REGUH</code><br><code>REGUP</code></p><p>Ödeme çalıştırmasının başlık ve kalemleri</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="flow-box"><h4>📖 Muhasebe belgesi</h4><p><code>BKPF · BSEG</code><br><code>BSIK · BSAK</code><br><code>BSID · BSAD</code></p><p>Belgeler ve açık/kapalı kalemler</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="flow-box"><h4>📊 Banka ekstresi</h4><p><code>FEBKO</code><br><code>FEBEP</code><br><code>FEBRE · FEBCL</code></p><p>Ekstre başlığı, kalemleri ve açıklamaları</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="footer-note">S/4HANA’da kalem verisinin ana kaynağı ACDOCA’dır; BSIK/BSAK uyumluluk görünümüdür.</div>', unsafe_allow_html=True)

elif idx == 14:
    st.markdown('<div class="slide-tag">SAP VERİ MODELİ</div>', unsafe_allow_html=True)
    st.header("Ödeme: request alanlarının kaynağı")

    df = pd.DataFrame(
        [
            {"XML alanı": "Reference", "SAP alanı": "REGUH-VBLNR", "Açıklama": "Ödeme belgesi numarası"},
            {"XML alanı": "Amount", "SAP alanı": "REGUH-RBETR", "Açıklama": "Yerel para birimi tutarı"},
            {"XML alanı": "currency", "SAP alanı": "REGUH-WAERS", "Açıklama": "Para birimi anahtarı"},
            {"XML alanı": "ValueDate", "SAP alanı": "REGUH-ZALDT", "Açıklama": "Ödeme belgesinin kayıt tarihi"},
            {"XML alanı": "Creditor / Name", "SAP alanı": "REGUH-ZNME1", "Açıklama": "Alıcının adı"},
            {"XML alanı": "Creditor / Iban", "SAP alanı": "REGUH-ZIBAN", "Açıklama": "Alıcı IBAN’ı (ana veri: LFBK, TIBAN)"},
            {"XML alanı": "Fatura kalemleri", "SAP alanı": "REGUP-BELNR / GJAHR / BUZEI", "Açıklama": "Ödemenin kapattığı faturalar"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">Eşleştirme örnektir. Çalıştırma LAUFD ve LAUFI ile tanımlanır; kendi formatınıza göre uyarlayın.</div>', unsafe_allow_html=True)

elif idx == 15:
    st.markdown('<div class="slide-tag">SAP VERİ MODELİ</div>', unsafe_allow_html=True)
    st.header("Ekstre: mutabakat alanlarının kaynağı")

    df = pd.DataFrame(
        [
            {"Tablo": "FEBKO", "Alanlar": "KUKEY, BUKRS", "Açıklama": "Ekstre başlığı ve şirket kodu"},
            {"Tablo": "FEBKO", "Alanlar": "HBKID, HKTID, AZDAT", "Açıklama": "House bank, hesap ve ekstre tarihi"},
            {"Tablo": "FEBEP", "Alanlar": "KUKEY, ESNUM", "Açıklama": "Ekstre kalemini tanımlayan anahtar"},
            {"Tablo": "FEBEP", "Alanlar": "VALUT, KWBTR", "Açıklama": "Valör tarihi ve tutar"},
            {"Tablo": "FEBEP", "Alanlar": "VGEXT, VGINT, BELNR", "Açıklama": "İşlem kodu, kayıt kuralı ve oluşan belge"},
            {"Tablo": "FEBRE", "Alanlar": "VWEZW", "Açıklama": "Ödeme açıklaması; referans çıkarılan metin"},
            {"Tablo": "FEBCL", "Alanlar": "KOART, AGKON, SELFD, SELVON", "Açıklama": "Eşleştirilecek hesap ve arama kriteri"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">KUKEY ve ESNUM başlık ile kalemleri bağlar; FEBEP’te tutar hesap para birimindedir.</div>', unsafe_allow_html=True)

elif idx == 16:
    st.markdown('<div class="slide-tag">SAP VERİ MODELİ</div>', unsafe_allow_html=True)
    st.header("Belge ve ana veri: eşleştirme hedefleri")

    df = pd.DataFrame(
        [
            {"Tablo": "BKPF", "Alanlar": "BUKRS, BELNR, GJAHR, XBLNR", "Açıklama": "Belge anahtarı ve referans numarası"},
            {"Tablo": "BSEG", "Alanlar": "BUZEI, KOART, HKONT", "Açıklama": "Kalem, hesap türü ve defter hesabı"},
            {"Tablo": "BSEG", "Alanlar": "LIFNR, KUNNR, WRBTR", "Açıklama": "Satıcı, müşteri ve tutar"},
            {"Tablo": "BSEG", "Alanlar": "ZUONR, SGTXT", "Açıklama": "Atama ve kalem metni (eşleştirme alanları)"},
            {"Tablo": "BSEG", "Alanlar": "AUGBL, AUGDT", "Açıklama": "Kapatma belgesi ve tarihi"},
            {"Tablo": "LFBK, TIBAN", "Alanlar": "LIFNR, BANKN, IBAN", "Açıklama": "Satıcı banka hesabı ve IBAN"},
            {"Tablo": "T012K", "Alanlar": "HBKID, HKTID, HKONT", "Açıklama": "House bank hesabı ve defter hesabı"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">S/4HANA’da kalem verisinin ana kaynağı ACDOCA’dır; alanları SE11 ile sisteminizde doğrulayın.</div>', unsafe_allow_html=True)

elif idx == 17:
    st.markdown('<div class="slide-tag">GELİŞTİRME</div>', unsafe_allow_html=True)
    st.header("Geliştirme ve test sürecinde destek")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="flow-box"><h4>🔗 Mapping ve FS</h4><p>Banka şemasını okuyup alan eşleştirme tablosu ve fonksiyonel spesifikasyon taslağı çıkarır</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="flow-box"><h4>🗄 Test verisi</h4><p>Başarılı, reddedilen ve uç durumlar için anonim örnek XML üretir</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h4>&lt;/&gt; Kod</h4><p>ABAP, CPI veya XSLT dönüşümleri için taslak yazar, mevcut kodu açıklar</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="flow-box"><h4>🔍 Log analizi</h4><p>Hata loglarını yorumlar, olası nedenleri ve kontrol adımlarını sıralar</p></div>', unsafe_allow_html=True)

elif idx == 18:
    st.markdown('<div class="slide-tag">RİSKLER</div>', unsafe_allow_html=True)
    st.header("Riskler ve kontrol noktaları")

    df = pd.DataFrame(
        [
            {"Risk": "Hassas veri paylaşımı", "Önlem": "IBAN, ünvan ve tutarları anonimleştir"},
            {"Risk": "Hatalı öneri", "Önlem": "Test sisteminde doğrula, kritik kuralları gözden geçir"},
            {"Risk": "Finansal karar", "Önlem": "Ödeme onayı ve bankaya gönderim insanda kalsın"},
            {"Risk": "Spesifikasyon farkı", "Önlem": "Banka şema sürümünü her istekte belirt"},
        ]
    )
    st.table(df)
    st.markdown('<div class="footer-note">Yapay zeka öneri ve kontrol katmanıdır; karar ve onay yetkisi süreç sahibinde kalır.</div>', unsafe_allow_html=True)

elif idx == 19:
    st.markdown('<div class="slide-tag">BAŞLANGIÇ</div>', unsafe_allow_html=True)
    st.header("Başlangıç için üç adım")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="flow-box"><h3>▶ 1. Pilot</h3><p>Tek bir akışı seç; örneğin ödeme request doğrulaması</p><p><b>Çıktı:</b> ilk kontrol kuralları</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="flow-box"><h3>📊 2. Ölç</h3><p>Yakalanan hata sayısını ve kazanılan süreyi izle</p><p><b>Çıktı:</b> önce/sonra farkı</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="flow-box"><h3>🌐 3. Genişlet</h3><p>Response yorumlama ve mutabakat süreçlerine yay</p><p><b>Çıktı:</b> genişleyen kapsam</p></div>', unsafe_allow_html=True)
