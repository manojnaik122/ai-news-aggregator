import streamlit as st
import requests
import pandas as pd
import os  # NEW

# API URL
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# Page configuration
st.set_page_config(
    page_title="AI News Aggregator",
    page_icon="📰",
    layout="wide"
)

# Main heading

# Main heading
st.title("📰 AI News Aggregator")
st.write("Your AI-powered technology news platform")

# NEW: Refresh News button
if st.button("🔄 Refresh News"):

    try:
        with st.spinner("Collecting and processing latest technology news..."):

            refresh_response = requests.post(
                f"{API_URL}/refresh",
                timeout=300
            )

            refresh_response.raise_for_status()

            refresh_result = refresh_response.json()

        st.success("News refreshed successfully!")

        # Display refresh statistics
        database_stats = refresh_result["database"]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "New Articles",
            database_stats["new_articles"]
        )

        col2.metric(
            "Existing Articles Skipped",
            database_stats["existing_articles_skipped"]
        )

        col3.metric(
            "Total Vectors",
            refresh_result["total_vectors"]
        )

        st.write("AI Processing Results:")

        st.write(
            f"Summarized: {database_stats['summarized']} | "
            f"Categorized: {database_stats['categorized']} | "
            f"Sentiment Analyzed: {database_stats['sentiment_analyzed']}"
        )

    except requests.exceptions.RequestException as e:
        st.error(f"Refresh failed: {e}")

st.divider()

# Category filter
categories = [
    "All",
    "Artificial Intelligence",
    "Machine Learning",
    "Cybersecurity",
    "Startups",
    "Software",
    "Hardware",
    "Science & Technology",
    "Other"
]

selected_category = st.selectbox(
    "Filter news by category",
    categories
)

search_query = st.text_input(
    "🔍 Search Technology News",
    placeholder="Search AI, Google, cybersecurity..."
)


# Pagination

# Initialize page number
if "page" not in st.session_state:
    st.session_state.page = 1

# Reset page when category or search changes
current_filters = (selected_category, search_query)

if "previous_filters" not in st.session_state:
    st.session_state.previous_filters = current_filters

if st.session_state.previous_filters != current_filters:
    st.session_state.page = 1
    st.session_state.previous_filters = current_filters


# Fetch articles and total count from FastAPI
try:
    params = {
        "limit": 20,
        "skip": (st.session_state.page - 1) * 20
    }

    count_params = {}

    if selected_category != "All":
        params["category"] = selected_category
        count_params["category"] = selected_category

    if search_query:
        params["search"] = search_query
        count_params["search"] = search_query

    # Get total article count
    count_response = requests.get(
        f"{API_URL}/articles/count",
        params=count_params
    )
    count_response.raise_for_status()

    total_articles = count_response.json()["total"]

    # Calculate total pages
    total_pages = max(1, (total_articles + 19) // 20)

    # Prevent page from exceeding the last page
    if st.session_state.page > total_pages:
        st.session_state.page = total_pages

    # Get articles for current page
    response = requests.get(
        f"{API_URL}/articles",
        params=params
    )

    response.raise_for_status()
    articles = response.json()

    # Pagination controls
    col1, col2, col3 = st.columns([1, 2, 1])

    with col1:
        if st.button(
            "⬅ Previous",
            disabled=st.session_state.page == 1
        ):
            st.session_state.page -= 1
            st.rerun()

    with col2:
        st.write(
            f"Page {st.session_state.page} of {total_pages}"
        )

    with col3:
        if st.button(
            "Next ➡",
            disabled=st.session_state.page >= total_pages
        ):
            st.session_state.page += 1
            st.rerun()

    # Display articles
    st.subheader("Latest Technology News")

    if articles:
        for article in articles:

            with st.container(border=True):

                st.subheader(article["title"])

                st.write(article["summary"])

                st.caption(
                    f"Source: {article['source']} | "
                    f"Category: {article['category']} | "
                    f"Sentiment: {article['sentiment']}"
                )

                st.markdown(
                    f"[Read Original Article]({article['url']})"
                )

    else:
        st.info("No articles available.")

except requests.exceptions.RequestException as e:
    st.error(f"Could not connect to FastAPI: {e}")


# -------------------------------
# NEWS ANALYTICS
# -------------------------------

st.divider()

st.header("📊 News Analytics")

try:
    analytics_response = requests.get(
        f"{API_URL}/articles",
       params = {
    "limit": 100,
    "skip": (st.session_state.page - 1) * 20
}
    )

    analytics_response.raise_for_status()

    analytics_articles = analytics_response.json()

    if analytics_articles:

        df = pd.DataFrame(analytics_articles)

        # Total articles
        st.subheader("Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Articles", len(df))
        col2.metric("Categories", df["category"].nunique())
        col3.metric("News Sources", df["source"].nunique())

        st.divider()

        # Articles by category
        st.subheader("📰 Articles by Category")

        category_counts = df["category"].value_counts()

        st.bar_chart(category_counts)

        # Sentiment distribution
        st.subheader("😊 Sentiment Distribution")

        sentiment_counts = df["sentiment"].value_counts()

        st.bar_chart(sentiment_counts)

        # Articles by source
        st.subheader("🌐 Articles by News Source")

        source_counts = df["source"].value_counts()

        st.bar_chart(source_counts)

    else:
        st.info("No articles available for analytics.")

except requests.exceptions.RequestException as e:
    st.error(f"Analytics error: {e}")


# -------------------------------
# SMART SEMANTIC SEARCH
# -------------------------------

st.divider()

st.header("🔍 Smart Semantic Search")

st.write(
    "Find technology news based on meaning, "
    "not just exact keywords."
)

semantic_query = st.text_input(
    "Describe what you want to find",
    placeholder="Example: How is AI changing healthcare?"
)

if st.button("Search Articles"):

    if semantic_query:

        try:
            response = requests.get(
                f"{API_URL}/semantic-search",
                params={
                    "query": semantic_query,
                    "limit": 5
                }
            )

            response.raise_for_status()

            results = response.json()

            if results:
                st.subheader("Relevant Articles")

                for article in results:

                    with st.container(border=True):

                        st.subheader(article["title"])

                        st.write(article["content"])

                        st.caption(
                            f"Category: {article['category']} | "
                            f"Source: {article['source']}"
                        )

                        st.markdown(
                            f"[Read Original Article]({article['url']})"
                        )

            else:
                st.info("No relevant articles found.")

        except requests.exceptions.RequestException as e:
            st.error(f"Search error: {e}")

    else:
        st.warning("Please enter a search query.")


# -------------------------------
# AI NEWS CHATBOT
# -------------------------------

st.divider()

st.header("🤖 AI News Assistant")

st.write(
    "Ask questions about the technology news collected by our system."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        # Display sources for assistant responses
        if message["role"] == "assistant" and "sources" in message:
            st.subheader("Sources")

            for source in message["sources"]:
                st.markdown(
                    f"- [{source['title']}]({source['url']})"
                )

# Chat input
question = st.chat_input("Ask something about technology news...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Get answer from FastAPI
    try:
        response = requests.post(
            f"{API_URL}/ask",
            json={"question": question}
        )

        response.raise_for_status()
        result = response.json()

        answer = result["answer"]
        sources = result["sources"]

        # Display AI answer
        with st.chat_message("assistant"):
            st.write(answer)

            st.subheader("Sources")

            for source in sources:
                st.markdown(
                    f"- [{source['title']}]({source['url']})"
                )

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })

    except requests.exceptions.RequestException as e:
        st.error(f"Chatbot error: {e}")
