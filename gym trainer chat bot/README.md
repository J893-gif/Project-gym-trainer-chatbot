# Personal Gym Trainer Chatbot

A personal gym trainer chatbot application that provides personalized workout advice and motivation using AI.

## Features

- Personalized workout recommendations based on user profile
- Interactive chat interface using Streamlit
- AI-powered responses using Google's Gemini model
- User-friendly interface with sidebar for profile information

## Setup Instructions

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/gym-trainer-chatbot.git
    cd gym-trainer-chatbot
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python -m venv .venv
    # On Windows
    .venv\\Scripts\\activate
    # On macOS/Linux
    source .venv/bin/activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** in the root directory with your Gemini API key:

    ```
    GEMINI_API_KEY="your_api_key_here"
    ```

5.  **Run the application:**

    - **Start the FastAPI backend:**
      Open a terminal and run:

      ```bash
      uvicorn main:app --reload
      ```

      The backend will be available at `http://127.0.0.1:8000`.

    - **Start the Streamlit frontend:**
      Open a second terminal and run:
      ```bash
      streamlit run frontend.py
      ```
      The frontend will be available at `http://localhost:8501`.

## Usage

1.  Open the Streamlit interface in your web browser (usually `http://localhost:8501`).
2.  Fill in your profile information in the sidebar (Gender, Age, Fitness Level, Goals).
3.  Type your question or request in the text area.
4.  Click "Get My Workout Plan".

The chatbot will provide personalized workout advice, motivation, and guidance based on your profile.
