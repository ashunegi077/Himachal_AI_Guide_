

import os
import requests
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Himachal AI Guide",
    page_icon="🏔️",
    layout="wide"
)

# API connection
api_key = os.environ.get("GROQ_API_KEY")
try:
    api_key = st.secrets.get("GROQ_API_KEY", api_key)
except Exception:
    pass
destination_galleries = {
    "Shimla": [
        "https://images.unsplash.com/photo-1597074866923-dc0589150358?w=1000",
        "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=1000",
        "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=1000"
    ],
    "Jaghori": [
        "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1000",
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=1000",
        "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=1000"
    ],
    "Manali": [
        "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=1000",
        "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=1000",
        "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1000"
    ],
    "Spiti Valley": [
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=1000",
        "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=1000",
        "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1000"
    ],
    "Dharamshala": [
        "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=1000",
        "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=1000",
        "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=1000"
    ]
}

# Destination database
destinations = {
    "Shimla": {
        "district": "Shimla",
        "places": ["Mall Road", "Kufri", "Jakhoo Temple"],
        "food": ["Siddu", "Madra"],
        "best_for": "Family trips and sightseeing",
        "lat": 31.1048, "lon": 77.1734
    },
    "Jaghori": {
        "district": "Shimla",
        "places": [
            "Devta Nag Temple",
            "Jaghori Sar",
            "Shrikhand Mahadev View"
        ],
        "food": ["Siddu", "Madra", "Kullu traditional food"],
        "best_for": "Adventure and trekking",
        "lat": None, "lon": None
    },
    "Manali": {
        "district": "Kullu",
        "places": ["Solang Valley", "Hidimba Temple", "Old Manali"],
        "food": ["Trout Fish", "Siddu"],
        "best_for": "Adventure and mountains",
        "lat": 32.2396, "lon": 77.1887
    },
    "Spiti Valley": {
        "district": "Lahaul and Spiti",
        "places": ["Kaza", "Key Monastery", "Chandratal"],
        "food": ["Thukpa", "Momos"],
        "best_for": "Adventure and nature",
        "lat": 32.2260, "lon": 78.0700
    },
    "Dharamshala": {
        "district": "Kangra",
        "places": ["McLeod Ganj", "Triund", "Bhagsunag Waterfall"],
        "food": ["Momos", "Thukpa"],
        "best_for": "Mountains and Tibetan culture",
        "lat": 32.2190, "lon": 76.3234
    }
}

# Navigation
st.sidebar.title("🏔️ Himachal Guide")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Explore Destinations",
        "AI Trip Planner",
        "Weather Updates",
        "Budget Calculator",
        "Hotels Guide",
        "Adventure Guide",
        "Food Guide",
        "Travel Safety",
        "AI Travel Assistant"
    ]
)

language = st.sidebar.selectbox(
    "Language / भाषा",
    ["English", "हिंदी"]
)

# Reusable AI function
def ask_ai(question, system_prompt):
    if not api_key:
        return "Groq API key is missing. Please check Streamlit Secrets."

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    return response.choices[0].message.content


# HOME
if page == "Home":

    st.title("🏔️ Himachal AI Guide")
    st.subheader("Discover the beauty of Himachal Pradesh")

    st.write(
        "Your smart travel companion for exploring "
        "the mountains, culture and adventures of Himachal."
    )

    st.success("Welcome to Himachal Pradesh!")

    st.markdown("### Explore Himachal")

    col1, col2, col3 = st.columns(3)

    col1.metric("Destinations", len(destinations))
    col2.metric("Travel Tools", "9")
    col3.metric("AI Assistant", "Available")

    st.markdown("### Popular Destinations")

    cols = st.columns(3)

    for i, name in enumerate(destinations):
        with cols[i % 3]:
            st.markdown(f"#### 📍 {name}")
            st.write(destinations[name]["best_for"])

    st.info("Select a feature from the sidebar to start exploring.")


# EXPLORE DESTINATIONS
elif page == "Explore Destinations":

    st.title("📍 Explore Himachal Pradesh")

    place = st.selectbox(
        "Choose destination",
        list(destinations.keys())
    )

    details = destinations[place]

    st.subheader(f"🏔️ {place}")
    st.markdown("### 📸 Destination Photo Gallery")

    images = destination_galleries.get(place, [])
    
    cols = st.columns(3)
    
    for i, image_url in enumerate(images):
        with cols[i % 3]:
            st.image(image_url, use_container_width=True)

    st.write("**District:**", details["district"])

    st.markdown("### Places to Visit")

    for item in details["places"]:
        st.write("📍", item)

    st.markdown("### Local Food")

    for item in details["food"]:
        st.write("🍲", item)

    st.markdown("### Best For")
    st.info(details["best_for"])

    if details["lat"] is not None:
        st.markdown("### Destination Map")
        st.map({
            "latitude": [details["lat"]],
            "longitude": [details["lon"]]
        })

    else:
        st.warning(
            "A verified map location for Jaghori "
            "has not been added yet."
        )

    st.markdown("### More Information")

    st.link_button(
        "Search destination on Google Maps",
        f"https://www.google.com/maps/search/?api=1&query={place.replace(' ', '+')}+Himachal+Pradesh"
    )


# AI TRIP PLANNER
elif page == "AI Trip Planner":

    st.title("🧭 AI Smart Trip Planner")

    st.write("Create a travel itinerary based on your needs.")

    place = st.selectbox(
        "Select destination",
        list(destinations.keys())
    )

    days = st.number_input(
        "Number of days",
        min_value=1,
        max_value=30,
        value=3
    )

    budget = st.number_input(
        "Total budget (₹)",
        min_value=1000,
        value=10000,
        step=1000
    )

    travellers = st.number_input(
        "Number of travellers",
        min_value=1,
        max_value=20,
        value=2
    )

    style = st.selectbox(
        "Travel style",
        [
            "Adventure",
            "Family trip",
            "Nature and relaxation",
            "Budget travel",
            "Photography",
            "Culture and food"
        ]
    )

    if st.button("✨ Generate My Trip", type="primary"):

        with st.spinner("Creating your travel plan..."):

            question = f"""
            Create a practical {days}-day travel itinerary for {place},
            Himachal Pradesh.

            Budget: Rs. {budget}
            Travellers: {travellers}
            Travel style: {style}

            Include:
            1. Daily itinerary
            2. Places to visit
            3. Food recommendations
            4. Estimated transport costs
            5. Estimated accommodation costs
            6. Important travel tips
            7. Budget breakdown

            Do not invent hotel bookings, prices or opening hours.
            Clearly label estimated costs.
            Mention when information needs verification.
            """

            prompt = (
                "You are an expert Himachal Pradesh travel planner. "
                "Create realistic and useful itineraries. "
                "Use simple Hindi." if language == "हिंदी"
                else "You are an expert Himachal Pradesh travel planner. "
                "Create realistic and useful itineraries in simple English."
            )

            try:
                answer = ask_ai(question, prompt)
                st.markdown("### Your Personal Travel Plan")
                st.markdown(answer)

            except Exception as e:
                st.error(f"Unable to generate plan: {e}")


# WEATHER
elif page == "Weather Updates":

    st.title("🌦️ Himachal Weather Updates")

    place = st.selectbox(
        "Select destination",
        list(destinations.keys())
    )

    details = destinations[place]

    if st.button("Check Weather", type="primary"):

        if details["lat"] is None:
            st.warning("Verified coordinates are not available for this destination yet.")

        else:
            try:
                url = "https://api.open-meteo.com/v1/forecast"

                params = {
                    "latitude": details["lat"],
                    "longitude": details["lon"],
                    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m",
                    "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                    "timezone": "auto"
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=15
                )

                response.raise_for_status()
                data = response.json()

                current = data["current"]

                col1, col2 = st.columns(2)

                col1.metric(
                    "Temperature",
                    f"{current['temperature_2m']} °C"
                )

                col2.metric(
                    "Feels Like",
                    f"{current['apparent_temperature']} °C"
                )

                st.write(
                    "Humidity:",
                    f"{current['relative_humidity_2m']}%"
                )

                st.write(
                    "Wind Speed:",
                    f"{current['wind_speed_10m']} km/h"
                )

                st.markdown("### Next 7 Days")

                daily = data["daily"]

                st.dataframe({
                    "Date": daily["time"],
                    "Maximum °C": daily["temperature_2m_max"],
                    "Minimum °C": daily["temperature_2m_min"],
                    "Rain Chance %": daily["precipitation_probability_max"]
                }, use_container_width=True)

                st.caption("Weather data: Open-Meteo. Forecasts can change.")

            except Exception as e:
                st.error(f"Weather service unavailable: {e}")


# BUDGET CALCULATOR
elif page == "Budget Calculator":

    st.title("💰 Travel Budget Calculator")

    travellers = st.number_input(
        "Number of travellers",
        min_value=1,
        value=2
    )

    days = st.number_input(
        "Number of days",
        min_value=1,
        value=3
    )

    hotel = st.number_input(
        "Hotel cost per room per night (₹)",
        min_value=0,
        value=1500
    )

    rooms = st.number_input(
        "Number of rooms",
        min_value=1,
        value=1
    )

    food = st.number_input(
        "Food cost per person per day (₹)",
        min_value=0,
        value=500
    )

    transport = st.number_input(
        "Total transport cost (₹)",
        min_value=0,
        value=3000
    )

    activities = st.number_input(
        "Activities and other expenses (₹)",
        min_value=0,
        value=2000
    )

    hotel_total = hotel * rooms * days
    food_total = food * travellers * days
    total = hotel_total + food_total + transport + activities

    st.markdown("### Estimated Budget")

    st.metric("Total Trip Cost", f"₹{total:,}")

    st.write("Hotel:", f"₹{hotel_total:,}")
    st.write("Food:", f"₹{food_total:,}")
    st.write("Transport:", f"₹{transport:,}")
    st.write("Activities:", f"₹{activities:,}")

    st.info(
        f"Estimated cost per person: ₹{total // travellers:,}"
    )


# HOTEL GUIDE
elif page == "Hotels Guide":

    st.title("🏨 Himachal Accommodation Guide")

    place = st.selectbox(
        "Select destination",
        list(destinations.keys())
    )

    st.write(f"Find accommodation in **{place}**.")

    st.markdown("### Accommodation Types")

    st.write("- Budget: Hostels and guesthouses")
    st.write("- Mid-range: Hotels and homestays")
    st.write("- Premium: Resorts and luxury hotels")

    st.markdown("### Find Hotels")

    st.link_button(
        "Search hotels on Google Maps",
        f"https://www.google.com/maps/search/hotels+in+{place.replace(' ', '+')}+Himachal+Pradesh"
    )

    st.link_button(
        "Search accommodation on Booking.com",
        f"https://www.booking.com/searchresults.html?ss={place.replace(' ', '+')}+Himachal+Pradesh"
    )

    st.warning(
        "Check recent reviews, location, cancellation rules "
        "and total price before booking."
    )


# ADVENTURE GUIDE
elif page == "Adventure Guide":

    st.title("🧗 Adventure and Trekking Guide")

    activities = {
        "Trekking": [
            "Triund Trek",
            "Hampta Pass Trek",
            "Bhrigu Lake Trek"
        ],
        "Adventure": [
            "Paragliding in Bir Billing",
            "River rafting in Kullu",
            "Skiing in Solang Valley"
        ],
        "Nature": [
            "Camping",
            "Photography",
            "Mountain sightseeing"
        ]
    }

    for category, items in activities.items():

        st.markdown(f"### {category}")

        for item in items:
            st.write("•", item)

    st.warning(
        "Check weather, permits, local restrictions and "
        "operator safety before adventure activities."
    )


# FOOD GUIDE
elif page == "Food Guide":

    st.title("🍲 Taste Himachal Pradesh")

    food_items = {
        "Siddu": "Traditional steamed wheat dish.",
        "Madra": "Traditional Himachali curry.",
        "Dham": "Traditional festive Himachali meal.",
        "Babru": "Himachali stuffed fried bread.",
        "Thukpa": "Popular noodle soup in mountain regions.",
        "Momos": "Popular steamed or fried dumplings."
    }

    for food, description in food_items.items():

        with st.expander(food):
            st.write(description)


# TRAVEL SAFETY
elif page == "Travel Safety":

    st.title("🛡️ Himachal Travel Safety Guide")

    st.markdown("### Before Your Trip")

    st.write("""
    - Check weather and road conditions.
    - Carry identity documents.
    - Book verified accommodation.
    - Keep emergency contacts saved.
    - Carry necessary medicines.
    """)

    st.markdown("### During Your Trip")

    st.write("""
    - Avoid risky activities without trained guides.
    - Do not trek alone in unfamiliar areas.
    - Follow local instructions.
    - Avoid driving during dangerous weather.
    - Keep emergency supplies during remote travel.
    """)

    st.markdown("### Emergency Numbers")

    st.write("Police: 112")
    st.write("Ambulance: 108")

    st.warning(
        "For current road closures, landslides and weather warnings, "
        "check official government updates before travelling."
    )


# AI TRAVEL ASSISTANT
elif page == "AI Travel Assistant":

    st.title("🤖 Himachal AI Travel Assistant")

    st.write(
        "Ask questions about destinations, trekking, hotels, "
        "food, budgets and travel plans."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.rerun()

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

            try:

                prompt = (
                    "You are Himachal AI Guide, an expert travel assistant "
                    "for Himachal Pradesh. Always follow the destination "
                    "explicitly requested by the user. If the user says "
                    "Jaghori, answer about Jaghori, not Manali. Never change "
                    "the destination without asking. Known Jaghori information: "
                    "district Shimla; places include Devta Nag Temple, "
                    "Jaghori Sar and Shrikhand Mahadev View; food includes "
                    "Siddu and Madra; best for adventure and trekking. "
                    "Do not invent local details, prices or hotel availability. "
                    "Answer in simple Hindi." if language == "हिंदी"
                    else
                    "You are Himachal AI Guide, an expert travel assistant "
                    "for Himachal Pradesh. Always follow the destination "
                    "explicitly requested by the user. If the user says "
                    "Jaghori, answer about Jaghori, not Manali. Never change "
                    "the destination without asking. Known Jaghori information: "
                    "district Shimla; places include Devta Nag Temple, "
                    "Jaghori Sar and Shrikhand Mahadev View; food includes "
                    "Siddu and Madra; best for adventure and trekking. "
                    "Do not invent local details, prices or hotel availability. "
                    "Answer in simple English."
                )

                client = Groq(api_key=api_key)

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {"role": "system", "content": prompt}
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
