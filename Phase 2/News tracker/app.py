import streamlit as st
import requests
from datetime import datetime
import anthropic

# --- Configuration ---
CLAUDE_API_KEY = st.secrets["CLAUDE_API_KEY"]
NEWS_API_KEY = st.secrets["NEWS_API_KEY"]

client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

# --- Functions ---
def fetch_news():
    url = f"https://newsapi.org/v2/top-headlines?language=en&pageSize=10&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    return response.json().get("articles", [])

def summarize_article(content):
    prompt = f"""
    Summarize the following article in 2-3 lines.
    Also, classify the topic (e.g., Politics, Technology, Health).
    Extract key entities (people, places, organizations).

    Respond in the following format:
    Summary: ...
    Topic: ...
    Entities: ...
    
    Article:
    {content}
    """
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=500,
        temperature=0.5,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.content[0].text.strip()

# --- Streamlit UI ---
st.set_page_config(page_title="CJ News Tracker", layout="wide")
st.title("\U0001F4F0 CJ News Tracker")
st.write("Real-time summary and classification of trending news articles using Claude.")

news_articles = fetch_news()

for article in news_articles:
    col1, col2 = st.columns([1, 4])

    with col1:
        if article["urlToImage"]:
            st.image(article["urlToImage"], width=150, use_container_width=True)
        else:
            st.image("https://via.placeholder.com/150", width=150)

    with col2:
        st.markdown(f"### [{article['title']}]({article['url']})")
        st.caption(f"{article['source']['name']} | {article['publishedAt'][:10]}")
        st.write(article["description"] or "No description available.")

        if st.button(f"Summarize & Classify", key=article["url"]):
            full_content = article["content"] or article["description"]
            if full_content:
                with st.spinner("Analyzing article..."):
                    result = summarize_article(full_content)

                    # Parse Claude's structured response
                    lines = result.splitlines()
                    summary = next((l.split(":", 1)[1].strip() for l in lines if l.startswith("Summary:")), "")
                    topic = next((l.split(":", 1)[1].strip() for l in lines if l.startswith("Topic:")), "")
                    entities = next((l.split(":", 1)[1].strip() for l in lines if l.startswith("Entities:")), "")

                    st.success(summary)
                    st.markdown(f"**Topic**: {topic}")
                    st.markdown(f"**Entities**: {entities}")
            else:
                st.warning("No content available to summarize.")

    st.markdown("---")
