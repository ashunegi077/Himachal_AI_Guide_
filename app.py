
import os
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Himachal AI Guide",
    page_icon="🏔️",
    layout="wide"
)

# Groq AI connection
api_key = os.environ.get("GROQ_API_KEY")

# Destinations
destinations = {
    "Shimla": {
        "district": "Shimla",
        "places": ["Mall Road", "Kufri", "Jakhoo Temple"],
        "food": ["Siddu", "Madra"],
        "best_for": "Family trips and sightseeing"
    },
    "Jaghori": {
        "district": "Shimla",
        "places": [
            "Devta Nag Temple",
            "Jaghori Sar",
            "Shrikhand Mahadev View"
        ],
        "food": ["Siddu", "Madra", "Kullu traditional food"],
        "best_for": "Adventure and trekking"
    },
    "Manali": {
        "district": "Kullu",
        "places": ["Solang Valley", "Hidimba Temple", "Old Manali"],
        "food": ["Trout Fish", "Siddu"],
        "best_for": "Adventure and mountains"
    },
    "Spiti Valley": {
        "district": "Lahaul and Spiti",
        "places": ["Kaza", "Key Monastery", "Chandratal"],
        "food": ["Thukpa", "Momos"],
        "best_for": "Adventure and nature"
    },
    "Dharamshala": {
        "district": "Kangra",
        "places": ["McLeod Ganj", "Triund", "Bhagsunag Waterfall"],
        "food": ["Momos", "Thukpa"],
        "best_for": "Mountains and Tibetan culture"
    }
}

# Sidebar navigation
st.sidebar.title("🏔️ Himachal Guide")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Explore Destinations", "AI Travel Assistant"]
)

language = st.sidebar.selectbox(
    "Choose Language / भाषा चुनें",
    ["English", "हिंदी"]
)

# Home page
if page == "Home":

    st.title("🏔️ Himachal AI Guide")
    st.subheader("Discover the beauty of Himachal Pradesh")

    st.write(
        "Explore beautiful destinations, local food, "
        "adventure, trekking and travel experiences."
    )

    st.success("Welcome to Himachal Pradesh!")

    st.write("### Explore our destinations")

    for name in destinations:
        st.write("📍", name)

# Explore destinations
elif page == "Explore Destinations":

    st.title("Explore Himachal Pradesh")

    place = st.selectbox(
        "Select your destination",
        list(destinations.keys())
    )

    details = destinations[place]

    st.subheader("📍 " + place)
    st.write("**District:**", details["district"])

    st.write("### 🏔️ Places to Visit")
    for item in details["places"]:
        st.write("•", item)

    st.write("### 🍲 Local Food")
    for item in details["food"]:
        st.write("•", item)

    st.write("### ⭐ Best For")
    st.info(details["best_for"])

# AI Travel Assistant
elif page == "AI Travel Assistant":

    st.title("🤖 Himachal AI Travel Assistant")

    st.write(
        "Ask me about destinations, trekking, hotels, "
        "local food and travel plans in Himachal Pradesh."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_input = st.chat_input(
        "Ask anything about Himachal Pradesh..."
    )

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):

            if not api_key:
                st.error("Groq API key not connected. Please check setup.")

            else:
                try:
                    client = Groq(api_key=api_key)

                    system_prompt = (
                        "You are Himachal AI Guide, a travel assistant for Himachal Pradesh. "
                        "Always follow the destination explicitly requested by the user. "
                        "If the user says Jaghori, answer about Jaghori, not Manali. "
                        "Never change the user's requested destination without asking. "
                        "Your known Jaghori information: District Shimla; "
                        "places include Devta Nag Temple, Jaghori Sar and Shrikhand Mahadev View; "
                        "food includes Siddu and Madra; best for adventure and trekking. "
                        "If you do not know a local detail, say so honestly instead of inventing it. "
                        "Reply in simple English or Hindi based on the user's language."
                    )
                    

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {"role": "system", "content": system_prompt}
                        ] + st.session_state.messages
                    )

                    answer = response.choices[0].message.content

                    st.write(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"AI Error: {e}")
