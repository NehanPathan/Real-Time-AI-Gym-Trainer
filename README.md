# Real-Time AI Gym Trainer

Welcome! This project is a camera-based workout companion that helps you follow your form, keep track of repetitions, and hear short coaching cues while you exercise.

The app is built with Streamlit. It uses MediaPipe to follow body landmarks from the camera, exercise-specific rules to estimate movement and form, SQLite to save workout history, and OpenAI for optional spoken coaching.

## What you can do

- Choose squats, push-ups, dumbbell biceps curls, shoulder presses, or lunges.
- Set a target number of sets and repetitions.
- View live form details such as joint angles, alignment, depth, and balance.
- Track workout progress as repetitions and sets are completed.
- Save workout history locally in SQLite.
- Receive brief spoken feedback for workout events and detected form issues when an OpenAI API key is configured.

## How the project is organized

```text
Real_Time_Ai_GYM_Trainer/
├── LandingPage/                 # Separate landing-page files and font asset
├── MainApp/
│   ├── main.py                  # Streamlit app and workout screen
│   ├── requirements.txt         # Python packages used by the app
│   ├── core/                    # Shared exercise building blocks
│   ├── detectors/               # Rules for each supported exercise
│   ├── ml_models/               # MediaPipe pose model asset
│   ├── pages/                   # Streamlit pages
│   ├── services/
│   │   ├── auth/                # Simple username entry
│   │   ├── coaching/            # AI feedback, speech, and voice flow
│   │   ├── config/              # Exercises, metrics, and coaching prompt
│   │   ├── persistence/         # SQLite database access
│   │   ├── state/               # Initial Streamlit session state
│   │   ├── tracking/            # Workout progress and history updates
│   │   ├── ui/                   # Styles and browser-facing UI helpers
│   │   └── vision/              # Camera frames and pose processing
│   ├── static/                  # App styles and local font
│   └── data/                    # Created automatically for the local database
├── .gitignore                   # Keeps local and generated files out of Git
└── .python-version              # Preferred Python version for uv
```

## Get started on Windows

The project pins MediaPipe 0.10.14, so Python 3.12 is the recommended version. The commands below use [uv](https://docs.astral.sh/uv/) to create and manage the environment.

From this repository folder, run:

```powershell
uv venv --python 3.12 .venv
uv pip install --python .\.venv\Scripts\python.exe -r .\MainApp\requirements.txt
```

Add your OpenAI API key to `MainApp/.env` if you want AI voice coaching:

```text
OPENAI_API_KEY=your_api_key_here
```

Keep this file private. It is ignored by Git. The app can also read `OPENAI_API_KEY` from Streamlit secrets when deployed.

Start the app from the `MainApp` folder:

```powershell
cd .\MainApp
..\.venv\Scripts\python.exe -m streamlit run main.py
```

Streamlit will print a local address, usually `http://localhost:8501`. Open it in a browser, enter a username, choose a workout plan, and allow camera access when you start the workout. A camera and a well-lit space help pose tracking work smoothly.

## A few helpful details

### AI coaching

The live pose and form calculations run locally. Short language-model feedback and text-to-speech audio use the OpenAI API, so those coaching features need a valid API key and an internet connection. Without a working key, you can still explore the app; voice coaching may be unavailable.

### Workout history

The app creates `MainApp/data/exercise_data.db` the first time it runs. It stores usernames and completed exercise totals on this computer. The database is local app data and is intentionally excluded from Git.

### Camera access

The camera is accessed through the browser using WebRTC. Your browser may ask for permission when you begin a workout. For a deployed site, camera access generally requires a secure HTTPS page.

## What this project helped us learn

- How to bring camera video into a Streamlit app with WebRTC.
- How pose landmarks and exercise-specific rules can turn movement into useful feedback.
- How to keep workout progress in Streamlit session state while saving history in SQLite.
- How to connect language-model responses with speech so coaching can be heard during a workout.
- How important setup details are: a supported Python version, private API keys, and creating folders before writing local database files.

## Current scope

This is a learning and demonstration project. Camera-based pose estimates can be affected by lighting, camera angle, clothing, and how much of the body is visible. Use the feedback as a helpful guide, listen to your body, and choose movements that are right for you.

Thanks for stopping by! We hope this project gives you a useful starting point for exploring pose tracking, workout apps, and friendly AI coaching. Keep moving, keep learning, and have fun building.
