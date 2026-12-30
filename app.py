from pathlib import Path
import streamlit as st
from cleaner import plan, organize

st.set_page_config(page_title="Downloads Cleaner", page_icon="🧹", layout="wide")
st.title("🧹 Downloads Cleaner")
st.write("Preview file moves before organizing your folder. Nothing is deleted.")
folder = st.text_input("Folder to organize", str(Path.home() / "Downloads"))
if st.button("Scan folder", type="primary"):
    try:
        st.session_state["moves"] = plan(folder)
        st.success(f"Found {len(st.session_state['moves'])} file(s). Review the plan below.")
    except (ValueError, OSError) as exc:
        st.error(str(exc))
moves = st.session_state.get("moves", [])
if moves:
    st.dataframe([{"File": src.name, "Category": dst.parent.name, "Destination": str(dst)} for src, dst in moves], use_container_width=True)
    if st.button("Organize files"):
        try:
            count = organize(moves)
            st.success(f"Organized {count} file(s). Scan again to refresh.")
            st.session_state["moves"] = []
        except OSError as exc:
            st.error(f"Could not complete the operation: {exc}")
elif "moves" in st.session_state:
    st.info("No files found in this folder.")
