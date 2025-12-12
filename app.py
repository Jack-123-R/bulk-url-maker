import streamlit as st

st.set_page_config(
    page_title="Bulk Link Opener",
    page_icon="🔗",
    layout="centered",
)

st.title("🔗 Bulk Link Opener")
st.caption("Paste links → Ctrl + Click to open in new tabs (no downloads, no CORS)")

urls_text = st.text_area(
    "Paste links (one per line)",
    height=250,
    placeholder="""https://www.biorxiv.org/content/10.1101/2020.08.12.246843v2.full.pdf
https://arxiv.org/pdf/2512.10887
https://arxiv.org/abs/2401.12345""",
)

if st.button("Show Links", use_container_width=True):
    raw_urls = [u.strip() for u in urls_text.splitlines() if u.strip()]
    urls = list(dict.fromkeys(raw_urls))  # deduplicate, preserve order

    if not urls:
        st.error("No links provided.")
        st.stop()

    st.success(f"{len(urls)} links ready. Ctrl + Click to open.")

    st.markdown("---")

    for i, url in enumerate(urls, start=1):
        st.markdown(
            f"""
            <div style="margin-bottom:8px;">
                <a href="{url}" target="_blank" rel="noopener noreferrer">
                    {i}. {url}
                </a>
            </div>
            """,
            unsafe_allow_html=True,
        )
