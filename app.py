import streamlit as st
import pandas as pd
from model import archive, features, predict, threshold

st.set_page_config(page_title="SesiCheck • Risiko perkuliahan", layout="wide")
st.html("""
<style>
.stMainBlockContainer{max-width:1190px;padding:2rem 1.4rem}
header[data-testid=stHeader]{background:transparent;height:0}
.stApp{background:#f1f7fc}
[data-testid=stVerticalBlockBorderWrapper],.st-key-inputs,.st-key-results{background:white;border-radius:20px}
.st-key-inputs,.st-key-results{padding:22px 25px;border:1px solid #dae7f1;box-shadow:0 7px 22px #17476d08}
.hero{border-radius:22px;background:radial-gradient(circle at 89% 160%,#12a3cd 0 22%,transparent 22.2%),radial-gradient(circle at 85% 167%,#0983bb 0 30%,transparent 30.2%),linear-gradient(113deg,#032e5a,#005c9b 72%,#007cb4);color:white;padding:25px 32px;margin-bottom:4px}
.brand{font-weight:750;letter-spacing:-.5px;font-size:21px;display:flex;align-items:center;gap:9px}
.mark{background:#fff;color:#00639a;display:inline-grid;place-items:center;width:29px;height:29px;border-radius:9px;font-weight:900}
.tag{font-size:12px;font-weight:600;letter-spacing:.6px;color:#c1f1ff;margin-left:9px;border-left:1px solid #8ccee1;padding-left:16px}
.headline{font-size:clamp(24px,3vw,34px);font-weight:740;letter-spacing:-1px;margin:14px 0 3px;line-height:1.18}
.intro{font-size:15px;color:#e3f7ff;max-width:70%}
.heading{font-weight:750;color:#082f54;font-size:21px;letter-spacing:-.45px}
.sub{font-size:14px;color:#41617b;margin-top:2px}
[data-testid=stWidgetLabel] p{font-weight:600;font-size:14px}
[data-baseweb=input],[data-baseweb=select]>div{background:#f4f8fc;border:1px solid #cfdeeb;border-radius:10px}
[data-testid=stButton] button{border-radius:10px;font-weight:600}
.ring{width:202px;aspect-ratio:1;margin:14px auto 22px;display:grid;place-items:center;border-radius:50%;background:conic-gradient(var(--ink) var(--pct),#e5f0f8 0);position:relative}
.ring:after{content:'';position:absolute;inset:-4px;background:linear-gradient(#073353 0 21px,transparent 21px) top center/4px 100% no-repeat;transform:rotate(97.2deg)}
.core{width:174px;aspect-ratio:1;border-radius:50%;background:white;display:flex;flex-direction:column;align-items:center;justify-content:center}
.big{font-size:39px;line-height:1.24;font-weight:800;letter-spacing:-1.7px;color:#072f54}
.legend{text-align:center;color:#345773;font-size:14px;margin:-8px 0 17px}
.note{border-radius:14px;padding:16px 18px;line-height:1.45;font-size:14px}
.note strong{display:block;font-size:18px;margin-bottom:5px}
.fine{font-size:13px;color:#47637a;line-height:1.55}
@media(max-width:760px){.stMainBlockContainer{padding:1rem .8rem}.hero{padding:20px;background:linear-gradient(115deg,#032e5a,#006eab)}.intro{max-width:100%}.st-key-inputs,.st-key-results{padding:18px}.tag{font-size:10px}}
</style>
<div class="hero"><div class="brand"><span class="mark">✓</span>SesiCheck<span class="tag">DEMO AKADEMIK</span></div>
<div class="headline">Risiko gangguan perkuliahan</div>
<div class="intro">Tentukan sesi luring yang perlu dikonfirmasi pada H-1 pukul 18.00.</div></div>""")
state=st.session_state
def load(i):
    row=archive.iloc[i]
    for j,k in enumerate(features):
        x=row[k]
        state[k]=round(float(x)*100,2) if j in (0,2) else float(x) if j==5 else int(x)
    state.source=archive.index[i]
def manual():
    state.source="Simulasi manual"
if "source" not in state:
    load(0)

left,right=st.columns([1.55,1],gap="medium")
with left, st.container(key="inputs"):
    st.html('<div class="heading">Data sesi</div><div class="sub">Pilih contoh atau ubah nilai untuk memperbarui prediksi.</div>')
    b1,b2=st.columns(2)
    for i,b in enumerate((b1,b2)):
        b.button(f"Contoh {i+1}  ·  {archive.index[i]}",on_click=load,args=(i,),width="stretch",
                 type="primary" if state.source==archive.index[i] else "secondary")
    def number(i,title,lo,hi,step=1):
        st.number_input(title,lo,hi,step=step,key=features[i],on_change=manual)
    def choice(i,title,labels):
        st.selectbox(title,[0,1],format_func=lambda v:labels[v],key=features[i],on_change=manual)
    a,b=st.columns(2)
    with a:
        number(0,"Riwayat batal 30 hari (%)",0.,95.,.01)
        number(2,"Peluang hujan (%)",0.,100.,.01)
        number(4,"Beban mengajar (sesi)",1,5)
        number(6,"Pekan akademik",1,14)
        number(8,"Jumlah mahasiswa",18,51)
    with b:
        choice(1,"Konfirmasi dosen H-1",["Belum konfirmasi","Sudah konfirmasi"])
        choice(3,"Waktu mulai kelas",["Bukan pagi","Pagi"])
        number(5,"Jarak domisili dosen (km)",2.,65.,.01)
        choice(7,"Rapat struktural",["Tidak ada","Ada rapat"])
        st.html('<div style="height:12px"></div>')
        st.button("Atur ulang ke contoh 1",on_click=load,args=(0,),width="stretch")

values={k:state[k]/100 if j in (0,2) else state[k] for j,k in enumerate(features)}
p,y=predict(pd.DataFrame([values]))
score=float(p[0])
high=bool(y[0])
percent=f"{score:.2%}".replace(".",",")
ink,bg,fg=("#e47b16","#fff2db","#773600") if high else ("#0086c3","#e3f5fd","#004c77")
title="Prioritas konfirmasi" if high else "Pemantauan rutin"
detail=("Verifikasi jadwal dengan dosen atau petugas akademik sebelum memberi tahu mahasiswa." if high else
        "Pantau jadwal seperti biasa. Gangguan tetap mungkin terjadi meski skor di bawah ambang.")
with right,st.container(key="results"):
    st.html(f"""<div class="heading">Hasil prediksi</div><div class="sub">{state.source} · Data sintetis</div>
    <div class="ring" style="--pct:{score*100}%;--ink:{ink}"><div class="core"><span class="big">{percent}</span><span class="sub">Risiko gangguan</span></div></div>
    <div class="legend">Ambang konfirmasi <b>{threshold:.0%}</b> &nbsp; · &nbsp; Alert {int(high)}</div>
    <div class="note" style="color:{fg};background:{bg}"><strong>{title}</strong>{detail}</div>""")
    st.html('<div class="fine"><b>Logistic Regression · P14</b><br>Skor ≥ 27% memicu verifikasi manusia. Jangan membatalkan kelas atau menilai kinerja dosen berdasarkan skor.</div>')
    with st.expander("Cara membaca skor"):
        st.write("Model menggunakan sembilan fitur. Pipeline menstandarkan enam fitur numerik dan meneruskan tiga fitur biner. Keputusan memakai probabilitas sebelum pembulatan. Garis gelap pada lingkaran menandai ambang 27%.")
with st.expander("Evaluasi model dan batas penggunaan  ·  500 sesi uji sintetis"):
    st.table(pd.DataFrame({"Model":["Dummy prior","Logistic Regression"],"AP":["0,1960","0,5385"],"ROC-AUC":["0,5000","0,7982"],"Recall":["0,00%","54,08%"],"Biaya asumsi":["Rp14.700.000","Rp8.475.000"]}).set_index("Model"))
    st.write("Model mendeteksi 53 dari 98 gangguan. Ada 45 gangguan terlewat dan 69 peringatan keliru. Dengan asumsi biaya Rp150.000 per gangguan terlewat dan Rp25.000 per peringatan keliru, biaya simulasi turun 42,35%.")
    st.write("Recall sesi yang sudah dikonfirmasi hanya 16/46 (34,78%), dibandingkan 37/52 (71,15%) pada sesi yang belum dikonfirmasi. Data sintetis belum membuktikan kinerja di kampus nyata. Gunakan nilai rekaan tanpa data pribadi.")
