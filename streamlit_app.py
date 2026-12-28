"""AzSimple demosu (Streamlit). Saxlanmış cavabları göstərir, model canlı işləmir.

İşə salmaq: streamlit run streamlit_app.py
"""
import json
from pathlib import Path

import streamlit as st

LEVELS = {"Uşaq": "usaq", "Yeniyetmə": "yeniyetme", "Ümumi": "umumi"}
LIMITS = {"usaq": 12, "yeniyetme": 18, "umumi": 25}
MODELS = {
    "GPT-6.2 Sol (High)": "gpt",
    "Gemini Neon (High)": "gemini",
    "DeepSeek-chat": "deepseek",
    "Qwen2.5-3B, bizim təlimdən əvvəl": "zeroshot",
}


@st.cache_data
def load():
    raw = (Path(__file__).parent / "docs" / "data.js").read_text(encoding="utf-8")
    return json.loads(raw.removeprefix("window.DEMO = ").strip().rstrip(";"))


def stats(s):
    return f"Orta cümlə: **{s[0]} söz** · Uzun sözlər (4+ heca): **{s[1]}%**".replace(".", ",")


def show_text(text):
    # st.text formatlamanı dəyişmir: mətndəki "-", "1." kimi işarələr markdown sayılmır
    st.text(text)


def result(o, lv):
    numbers, words, added, long_s, noise, attribution = o["checks"]
    p = []
    if numbers: p.append("itən rəqəm: " + ", ".join(numbers))
    if words: p.append("itən vacib söz: " + ", ".join(words))
    if added: p.append("əlavə edilmiş söz: " + ", ".join(added))
    if long_s: p.append(f"{LIMITS[lv]} sözdən uzun cümlə: {long_s}")
    if noise: p.append("formatlama qalığı")
    if attribution: p.append("sitatın kimə aid olduğu itib")
    if p:
        st.error("Qaydalara uyğun deyil: " + "; ".join(p))
    else:
        st.success("Altı avtomatik yoxlamadan keçib (məna yoxlanmır)")


st.set_page_config(page_title="AzSimple demo", layout="wide")
st.title("AzSimple: Azərbaycanca mətn sadələşdirmə")
st.write("Mürəkkəb qanun və ya bank mətnini seç, oxucu səviyyəsini dəyiş və modelin cavabını orijinalla müqayisə et.")
st.warning(
    "Burada 8 seçilmiş mətn üçün modelin saxlanmış cavabları göstərilir, model canlı işləmir. "
    "Model hələ sınaq mərhələsindədir və bəzən mənanı dəyişir. Hüquqi və ya maliyyə qərarı üçün istifadə etmə."
)

data = load()
left, right = st.columns([2, 1])
item = left.selectbox("Mətn", data, format_func=lambda x: x["title"])
level = LEVELS[right.radio("Oxucu səviyyəsi", list(LEVELS), index=1, horizontal=True)]

a, b = st.columns(2)
with a.container(border=True):
    st.subheader("Orijinal mətn")
    show_text(item["text"])
    st.caption(stats(item["stats"]))
with b.container(border=True):
    st.subheader("AzSimple")
    out = item["out"]["azsimple"][level]
    show_text(out["text"])
    result(out, level)
    if level in item["notes"]:
        st.error("Ciddi məna səhvi: " + item["notes"][level])
    st.caption(stats(out["stats"]))

with st.container(border=True):
    name = st.selectbox("Başqa modellə müqayisə et", list(MODELS))
    other = item["out"][MODELS[name]][level]
    show_text(other["text"])
    result(other, level)
    st.caption(stats(other["stats"]))

st.caption("Ciddi məna səhvləri yalnız AzSimple cavabları üçün qeyd olunub, kiçik itkilər qeyd olunmaya bilər.")
