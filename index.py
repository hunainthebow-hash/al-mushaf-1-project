import requests
import streamlit as st

st.title("AL MUSHAF WEB APP")

merisurahlist=requests.get("https://api.alquran.cloud/v1/surah")

surahs =merisurahlist.json()["data"]

options=[]

for s in surahs:
    options.append(f"{s["number"]}| {s["name"]}")

item =st.selectbox("choose the surah" ,options)
surah_num=int(item.split("|")[0])    

meriayahlist=requests.get(f"https://api.alquran.cloud/v1/surah/{surah_num}/ar.abdurrahmaansudais")

ayahs =meriayahlist.json()["data"]["ayahs"]

for a in ayahs:
  st.success(a["numberInSurah"])
  st.write(a["text"])
  st.audio(a["audio"])




