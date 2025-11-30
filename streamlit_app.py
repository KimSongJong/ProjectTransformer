"""Streamlit UI for the Vietnamese sentiment classification app."""
from __future__ import annotations

import streamlit as st

from app.service import ClassificationResult, build_service


@st.cache_resource(show_spinner=False)
def get_service():
    return build_service()


def render_history():
    st.subheader("📚 Lịch sử phân loại")
    history = get_service().history()
    if not history:
        st.caption("Chưa có dữ liệu.")
        return
    st.dataframe(history, use_container_width=True, hide_index=True)
    if st.button("🗑️ Xóa toàn bộ lịch sử", type="secondary"):
        from app.storage import clear_all_sentiments
        clear_all_sentiments()
        st.success("Đã xóa toàn bộ lịch sử!")
        st.rerun()


def render_form():
    st.subheader("📝 Nhập câu tiếng Việt")
    text = st.text_area("Nhập tối đa 120 ký tự", height=120, key="input-text")
    classify = st.button("Phân loại cảm xúc", type="primary")
    if not classify:
        return
    if not text.strip():
        st.warning("Vui lòng nhập câu hợp lệ.")
        return
    try:
        with st.spinner("Đang phân loại..."):
            result: ClassificationResult = get_service().classify(text)
    except ValueError as exc:
        st.error(str(exc))
        return
    st.success(f"Nhãn cảm xúc: {result.sentiment}")
    st.caption(f"Độ tin cậy mô hình (thô): {result.score:.2f} - Nhãn gốc: {result.raw_label}")


def main():
    st.set_page_config(page_title="Vietnamese Sentiment", page_icon="🇻🇳")
    st.title("Phân loại cảm xúc tiếng Việt")
    st.write(
        "Ứng dụng demo dùng Transformer pre-trained để phân loại cảm xúc POSITIVE/NEUTRAL/NEGATIVE."
    )
    render_form()
    render_history()


if __name__ == "__main__":
    main()
