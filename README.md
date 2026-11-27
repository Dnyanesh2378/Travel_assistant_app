# MY VOYAGER

MY VOYAGER is an AI-powered travel planning web app built with Streamlit. It collects trip details from the user and uses Google's Gemini API to generate a personalized, bulleted itinerary.

## Features

- Choose a departure location and destination
- Select a departure date
- Specify whether you are travelling solo, with family, or with friends
- Set the trip duration (1-30 days)
- Choose a budget in Indian rupees (up to INR 1000000)
- Generate travel suggestions with Gemini
- Responsive glassmorphism interface with an animated Pexels background video

## Requirements

- Python 3.10 or later
- A Google Gemini API key
- Internet access for Gemini, Google Fonts, and the Pexels background video

The app uses these Python packages:

```text
streamlit
google-genai
python-dotenv
```

## Setup

1. Clone the repository and enter the application directory:

   ```bash
   cd travel_assistant
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install streamlit google-genai python-dotenv
   ```

4. Create a `.env` file in the `travel_assistant` directory:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   Keep this file private and do not commit it to source control.

## Run the app

From the `travel_assistant` directory, run:

```bash
streamlit run main.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in a browser.

## How to use

1. Enter the departure location.
2. Enter the destination.
3. Select the departure date.
4. Choose your travel companions.
5. Set the number of travel days and budget.
6. Click **Plan Journey**.

The app sends the trip information to the Gemini model `gemini-3.5-flash-lite` and displays the returned itinerary.

## Project structure

```text
travel_assistant/
├── main.py       # Streamlit interface and Gemini API integration
├── README.md     # Project documentation
└── .env          # Local API-key configuration (not committed)
```

## Notes

- The departure date defaults to November 27, 2026.
- A destination and completed trip details are required before generating a plan.
- The app does not currently provide live booking, pricing, visa, or availability information.
