import streamlit as st
from google import genai
from datetime import date
import time
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()
st.set_page_config(
    page_title="MY VOYAGER",
    page_icon="🌎",  # Optional: sets the browser tab favicon
)

st.title("🌎 MY VOYAGER ")
import streamlit as st
import streamlit.components.v1 as components


# 1. Page Configuration
st.set_page_config(
    page_title="MY VOYAGER | AI Travel Assistant",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Live Background Video URL
video_url = "https://videos.pexels.com/video-files/1093662/1093662-hd_1920_1080_30fps.mp4"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Poppins:wght@300;400;600&display=swap');

    /* Transparent background so the live video shows through */
    .stApp {{
        background: transparent;
        font-family: 'Poppins', sans-serif;
    }}

    header {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    /* Fullscreen Live Background Video */
    #bg-video {{
        position: fixed;
        right: 0;
        bottom: 0;
        min-width: 100%;
        min-height: 100%;
        width: auto;
        height: auto;
        z-index: -2;
        object-fit: cover;
        filter: brightness(0.75);
    }}

    /* Subtle dark gradient overlay for readable text */
    .video-overlay {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(180deg, rgba(10, 25, 47, 0.45) 0%, rgba(10, 25, 47, 0.75) 100%);
        z-index: -1;
        pointer-events: none;
    }}

    /* Glassmorphism Hero Container */
    .hero-box {{
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.22);
        border-radius: 24px;
        padding: 3rem 2rem;
        text-align: center;
        margin-top: 0.5rem;
        margin-bottom: 2.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        animation: floatHero 6s ease-in-out infinite;
    }}

    /* Gentle floating motion for the hero card */
    @keyframes floatHero {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
    }}

    .hero-title {{
        font-family: 'Playfair Display', serif;
        font-size: 4rem;
        font-weight: 700;
        background: linear-gradient(90deg, #FFFFFF, #7FDBFF, #FFDC00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        letter-spacing: 1px;
    }}

    .hero-subtitle {{
        font-size: 1.2rem;
        color: #E2E8F0;
        font-weight: 300;
        max-width: 700px;
        margin: 0 auto 1.2rem auto;
        line-height: 1.6;
    }}

    .badge {{
        display: inline-block;
        background: rgba(127, 219, 255, 0.2);
        color: #7FDBFF;
        border: 1px solid #7FDBFF;
        padding: 0.35rem 1rem;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }}

    /* Feature Cards */
    .feature-card {{
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 18px;
        padding: 1.8rem;
        text-align: center;
        color: white;
        transition: transform 0.3s ease, border-color 0.3s ease;
        height: 100%;
    }}

    .feature-card:hover {{
        transform: translateY(-6px);
        border-color: #7FDBFF;
    }}

    .card-icon {{ font-size: 2.5rem; margin-bottom: 0.8rem; }}
    .card-title {{ font-size: 1.2rem; font-weight: 600; margin-bottom: 0.5rem; color: #FFFFFF; }}
    .card-text {{ font-size: 0.92rem; color: #CBD5E1; line-height: 1.5; }}
</style>

<!-- Live Looping Video & Overlay -->
<video autoplay muted loop playsinline id="bg-video">
    <source src="{video_url}" type="video/mp4">
</video>
<div class="video-overlay"></div>

<!-- Hero Section -->
<div class="hero-box">
    <div class="badge">✨ Your Intelligent Travel Companion</div>
    <div class="hero-title">MY Voyager</div>
    <div class="hero-subtitle">
        Discover curated itineraries, hidden local gems, and real-time travel insights tailored effortlessly to your journey.
    </div>
</div>
""", unsafe_allow_html=True)

# 3. Feature Cards Grid
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="card-icon">🗺️</div>
        <div class="card-title">Smart Itineraries</div>
        <div class="card-text">Day-by-day personalized travel plans optimized for your budget, pace, and interests.</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="card-icon">🧭</div>
        <div class="card-title">Local Hidden Gems</div>
        <div class="card-text">Go beyond tourist traps with authentic culinary spots, scenic routes, and cultural tips.</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="card-icon">✈️</div>
        <div class="card-title">Live Trip Concierge</div>
        <div class="card-text">Instant answers on packing lists, visa rules, currency conversion, and local phrases.</div>
    </div>
    """, unsafe_allow_html=True)

# 4. Interactive Input
st.markdown("<br>", unsafe_allow_html=True)
destination = st.text_input("Where are you dreaming of going next?", placeholder="e.g., 5 days in Bali, Indonesia...")
if st.button("Plan My Voyage 🚀", use_container_width=True):
    if destination:
        st.success(f"Charting your personalized itinerary for **{destination}**...")
    else:
        st.warning("Please enter a destination first!")

# # 1. Page Configuration
# st.set_page_config(
#     page_title="MY Voyager | AI Travel Assistant",
#     page_icon="🌍",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # 2. Live Background Video & Ambient Wave Sound URLs
# # Looping turquoise ocean waves video (Pexels CDN)
# video_url = "https://videos.pexels.com/video-files/1093662/1093662-hd_1920_1080_30fps.mp4"
# # Relaxing ocean waves sound effect (Pixabay CDN)
# audio_url = "https://cdn.pixabay.com/download/audio/2022/03/10/audio_c8c8a73467.mp3?filename=ocean-waves-112906.mp3"

# st.markdown(f"""
# <style>
#     @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Poppins:wght@300;400;600&display=swap');

#     /* Make Streamlit's default background transparent so the video shines through */
#     .stApp {{
#         background: transparent;
#         font-family: 'Poppins', sans-serif;
#     }}

#     header {{visibility: hidden;}}
#     footer {{visibility: hidden;}}

#     /* Fullscreen Live Background Video */
#     #bg-video {{
#         position: fixed;
#         right: 0;
#         bottom: 0;
#         min-width: 100%;
#         min-height: 100%;
#         width: auto;
#         height: auto;
#         z-index: -2;
#         object-fit: cover;
#         filter: brightness(0.75);
#     }}

#     /* Subtle dark gradient overlay so text stays crisp */
#     .video-overlay {{
#         position: fixed;
#         top: 0;
#         left: 0;
#         width: 100%;
#         height: 100%;
#         background: linear-gradient(180deg, rgba(10, 25, 47, 0.45) 0%, rgba(10, 25, 47, 0.75) 100%);
#         z-index: -1;
#         pointer-events: none;
#     }}

#     /* Glassmorphism Hero Container */
#     .hero-box {{
#         background: rgba(255, 255, 255, 0.08);
#         backdrop-filter: blur(14px);
#         -webkit-backdrop-filter: blur(14px);
#         border: 1px solid rgba(255, 255, 255, 0.22);
#         border-radius: 24px;
#         padding: 3rem 2rem;
#         text-align: center;
#         margin-top: 0.5rem;
#         margin-bottom: 2rem;
#         box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
#         animation: floatHero 6s ease-in-out infinite;
#     }}

#     /* Gentle floating animation for the hero card */
#     @keyframes floatHero {{
#         0%, 100% {{ transform: translateY(0px); }}
#         50% {{ transform: translateY(-6px); }}
#     }}

#     .hero-title {{
#         font-family: 'Playfair Display', serif;
#         font-size: 4rem;
#         font-weight: 700;
#         background: linear-gradient(90deg, #FFFFFF, #7FDBFF, #FFDC00);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 0.5rem;
#         letter-spacing: 1px;
#     }}

#     .hero-subtitle {{
#         font-size: 1.2rem;
#         color: #E2E8F0;
#         font-weight: 300;
#         max-width: 700px;
#         margin: 0 auto 1.2rem auto;
#         line-height: 1.6;
#     }}

#     .badge {{
#         display: inline-block;
#         background: rgba(127, 219, 255, 0.2);
#         color: #7FDBFF;
#         border: 1px solid #7FDBFF;
#         padding: 0.35rem 1rem;
#         border-radius: 50px;
#         font-size: 0.85rem;
#         font-weight: 600;
#         letter-spacing: 1.5px;
#         text-transform: uppercase;
#         margin-bottom: 1rem;
#     }}

#     /* Feature Cards */
#     .feature-card {{
#         background: rgba(255, 255, 255, 0.08);
#         backdrop-filter: blur(12px);
#         border: 1px solid rgba(255, 255, 255, 0.18);
#         border-radius: 18px;
#         padding: 1.8rem;
#         text-align: center;
#         color: white;
#         transition: transform 0.3s ease, border-color 0.3s ease;
#         height: 100%;
#     }}

#     .feature-card:hover {{
#         transform: translateY(-6px);
#         border-color: #7FDBFF;
#     }}

#     .card-icon {{ font-size: 2.5rem; margin-bottom: 0.8rem; }}
#     .card-title {{ font-size: 1.2rem; font-weight: 600; margin-bottom: 0.5rem; color: #FFFFFF; }}
#     .card-text {{ font-size: 0.92rem; color: #CBD5E1; line-height: 1.5; }}
# </style>

# <!-- Live Looping Video & Overlay -->
# <video autoplay muted loop playsinline id="bg-video">
#     <source src="{video_url}" type="video/mp4">
# </video>
# <div class="video-overlay"></div>

# <!-- Hero Section -->
# <div class="hero-box">
#     <div class="badge">✨ Your Intelligent Travel Companion</div>
#     <div class="hero-title">MY Voyager</div>
#     <div class="hero-subtitle">
#         Discover curated itineraries, hidden local gems, and real-time travel insights tailored effortlessly to your journey.
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # 3. Interactive Ocean Wave Sound Controller (Uses components.html so JavaScript executes cleanly)
# # components.html(f"""
# # <div style="display: flex; justify-content: center; margin-top: -15px; margin-bottom: 10px;">
# #     <audio id="wave-audio" loop>
# #         <source src="{audio_url}" type="audio/mpeg">
# #     </audio>
# #     <button id="sound-btn" onclick="toggleWaves()" style="
# #         background: rgba(127, 219, 255, 0.18);
# #         backdrop-filter: blur(10px);
# #         color: #FFFFFF;
# #         border: 1px solid rgba(127, 219, 255, 0.5);
# #         padding: 10px 22px;
# #         border-radius: 50px;
# #         font-family: 'Poppins', sans-serif;
# #         font-size: 14px;
# #         font-weight: 500;
# #         cursor: pointer;
# #         transition: all 0.3s ease;
# #         box-shadow: 0 4px 15px rgba(0,0,0,0.2);
# #     ">
# #         🌊 Play Ocean Waves Ambience
# #     </button>
# # </div>

# # <script>
# #     const audio = document.getElementById("wave-audio");
# #     const btn = document.getElementById("sound-btn");
# #     audio.volume = 0.25; // Gentle 25% background volume

# #     function toggleWaves() {{
# #         if (audio.paused) {{
# #             audio.play();
# #             btn.innerHTML = "🔊 Ocean Waves: ON (Click to Mute)";
# #             btn.style.background = "rgba(127, 219, 255, 0.35)";
# #             btn.style.borderColor = "#7FDBFF";
# #         }} else {{
# #             audio.pause();
# #             btn.innerHTML = "🌊 Play Ocean Waves Ambience";
# #             btn.style.background = "rgba(127, 219, 255, 0.18)";
# #         }}
# #     }}
# # </script>
# # """, height=60)

# # 4. Feature Cards Grid
# col1, col2, col3 = st.columns(3)

# with col1:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="card-icon">🗺️</div>
#         <div class="card-title">Smart Itineraries</div>
#         <div class="card-text">Day-by-day personalized travel plans optimized for your budget, pace, and interests.</div>
#     </div>
#     """, unsafe_allow_html=True)

# with col2:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="card-icon">🧭</div>
#         <div class="card-title">Local Hidden Gems</div>
#         <div class="card-text">Go beyond tourist traps with authentic culinary spots, scenic routes, and cultural tips.</div>
#     </div>
#     """, unsafe_allow_html=True)

# with col3:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="card-icon">✈️</div>
#         <div class="card-title">Live Trip Concierge</div>
#         <div class="card-text">Instant answers on packing lists, visa rules, currency conversion, and local phrases.</div>
#     </div>
#     """, unsafe_allow_html=True)

# # 5. Interactive Input
# st.markdown("<br>", unsafe_allow_html=True)
# destination = st.text_input("Where are you dreaming of going next?", placeholder="e.g., 5 days in Bali, Indonesia...")
# if st.button("Plan My Voyage 🚀", use_container_width=True):
#     if destination:
#         st.success(f"Charting your personalized itinerary for **{destination}**...")
#     else:
#         st.warning("Please enter a destination first!")
st.caption('Your own travel journey planner')

departure = st.text_input("From where you want to depart :")
destination = st.text_input("Where you want to go :-")

dept_date = st.date_input("Departure date", value=date(2026, 11, 27))
#arrival_destination =  st.date_input("Arrival date", value=date(2026, 11, 27))
along_with = st.radio("With whom are you travelling ?",("Family","friends","solo"))
days_travel = st.number_input("How many days:", min_value=1,max_value=30)
budget = st.slider("Select your budget range",1,1000000)

prompt = f" Suppose You are travel planner and user is saying he want to travel {destination} from {departure} having budget of {budget} rupees, user will travel from {dept_date} ,so plan a journey for user and {along_with} exploring for {days_travel} days.Share your answer in bulleted points."


if st.button("Plan Journey"):
    # st.write("Destination:",destination)
    # st.write("Days:",days_travel)
    # st.success("Congratulations, Wish you a very Happy Journey!!")
    # st.snow()
    interaction= client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt)
    with st.spinner("Wait for it...", show_time=True):
      time.sleep(5)
    st.success("Vola !! Here are some fabulous suggestions....")
    st.write(interaction.output_text)