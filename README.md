# Recipe & Nutrition Finder

A web application that lets users search real recipes and compare their
nutrition (calories, protein, carbs, fat) at a glance. Users can search by
keyword, filter by diet and maximum calories, and sort results by calories or
prep time.

Built with a Python **Flask** backend that acts as a secure proxy to the
[Spoonacular API](https://spoonacular.com/food-api), so the API key stays on
the server and is never exposed to the browser.

## Features

- Search recipes by keyword
- Filter by diet (vegetarian, vegan, gluten free, ketogenic, paleo)
- Filter by maximum calories per serving
- Sort by calories or preparation time
- Nutrition summary on every recipe card
- Graceful error handling (network failures, API rate limits, empty results)
- API key kept server-side and excluded from version control

## Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML, CSS, vanilla JavaScript
- **External API:** Spoonacular
- **Production server:** Gunicorn (behind Nginx / load balancer)

## API Used

This project uses the [Spoonacular API](https://spoonacular.com/food-api).
Official documentation: https://spoonacular.com/food-api/docs

You will need a free Spoonacular API key to run this project. Create a free
account at https://spoonacular.com/food-api and copy your key from the
Profile & API Key page.

## Running Locally

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd recipe-nutrition-app
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a file named `.env` in the project root (use `.env.example` as a
template) and add your Spoonacular key:

### 5. Run the app

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

### Deployment status

The application was fully developed and tested locally, and the complete source
code is available in this repository. The deployment to the provided web servers
(Web01 and Web02) and the load balancer (Lb01) could not be completed due to an
SSH access issue: the servers returned "Permission denied (publickey)" on every
connection attempt, even though my public SSH key is saved in my intranet profile
and a soft reboot of the servers was performed. This access issue was reported to
my facilitator. As a result, the deployment and load balancer steps described
above document the intended process, but the live deployed URL is not available.

### On each web server (Web01 and Web02)

1. Clone the repository and enter the project directory.
2. Create the virtual environment and install dependencies (steps above).
3. Create the `.env` file with the API key on the server (never committed).
4. Run the app with Gunicorn:

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

*(Deployment instructions will be finalized with the exact Nginx and load
balancer configuration once the servers are set up.)*

## Project Structure
recipe-nutrition-app/
├── app.py # Flask backend (serves frontend + proxies Spoonacular)
├── requirements.txt # Python dependencies
├── .env.example # Template for environment variables
├── .gitignore
├── static/
│ ├── style.css
│ └── script.js
└── templates/
└── index.html

## Credits

- Recipe and nutrition data: [Spoonacular API](https://spoonacular.com/food-api)
- Built as part of the ALU "Playing Around with APIs" assignment.

## Demo Video

Watch the demo (local application walkthrough): https://youtu.be/uhMv_NunIuI

The video demonstrates search, diet and calorie filtering, sorting, the nutrition
display, and error handling in the local application.