# Basketball Through Time 🏀

## About the Project
Basketball Through Time is a website that examines the orgin and history of basketball from its debut to all the way how it plays modernly. Remaining as one of the most dominating sports to this day.

The website also lets users discuss their memories while playing basketball with their friends and personal experiences

## Features
- **Homepage:** Introduction to the history of basketball.
- **History Timeline:** Explore important events in basketball history.
- **Memories:** View stories and experiences shared by users.
- **User Accounts:** Register, log in, and log out.
- **Add Memories:** Logged-in users can submit their own basketball stories.
- **Edit and Delete:** Users can edit or delete their own memories.

## Technologies Used
- Python
- Django
- HTML
- CSS
- SQLite
- Git and GitHub

## How to Run the Project

1. Clone the repository:
   ```bash
   git clone https://github.com/v12phillyboy/BasketballHistory.git
   ```

2. Open the project folder:
   ```bash
   cd BasketballHistory
   ```


```markdown
3. Install the required packages:
   ```bash
   python3 -m pip install django python-dotenv



4. Create a `.env` file in the main project folder (the same folder as `manage.py`).

   Add your own Django secret key to the file:

   ```text
   SECRET_KEY=your-own-secret-key

5. Run database migrations:
   ```bash
   python3 manage.py migrate
   ```

6. Start the development server:
   ```bash
   python3 manage.py runserver
   ```

7. Open your browser and visit:
   `http://127.0.0.1:8000/`

## Purpose
The purpose of the project to show case web development skills using Django,databases, html, css, python and CRUD.