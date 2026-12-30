import streamlit as st
from pathlib import Path
from cleaner import plan,organize
st.title("🧹 Downloads Cleaner"); folder=st.text_input("Folder",str(Path.home()/"Downloads")); preview=st.checkbox("Preview only",True)
if st.button("Scan"):
 try: st.session_state.items=plan(folder)
 except Exception as e: st.error(str(e))
if "items" in st.session_state:
 st.dataframe([{"file":s.name,"category":d.parent.name,"destination":str(d)} for s,d in st.session_state.items])
 if st.button("Organize"): st.json(organize(st.session_state.items,preview))