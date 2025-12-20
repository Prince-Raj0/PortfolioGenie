# PortfolioGenie 🧞‍♂️

**PortfolioGenie** is a powerful, Django-based web application that empowers professionals to create stunning, dynamic portfolios in minutes. Whether you are a Software Developer, UI/UX Designer, or Photographer, PortfolioGenie offers tailored templates to showcase your work effectively.

🔗 **Live Demo:** [https://portfoliogenie259.pythonanywhere.com/](https://portfoliogenie259.pythonanywhere.com/)

## 🚀 Features

* **Dynamic Template System:** Choose from professionally designed templates (SDE, UI/UX, Photography) that adapt to your content.
* **Visual Builder:** Fill in your details (Bio, Experience, Projects) using a smart form that handles validation and formatting.
* **Adaptive Theme:** Fully responsive design with automatic **Light/Dark mode** support based on system preferences.
* **User Dashboard:** Manage your profile, view your active portfolio, and update your data at any time.
* **Downloadable Code:** Users can download their generated portfolio as a complete source code package to host anywhere.
* **Secure Authentication:** Complete Login, Sign-up, and Password management system.

## 🛠️ Tech Stack

* **Backend:** Django (Python 3.10+)
* **Frontend:** HTML5, CSS3 (CSS Variables), JavaScript
* **Database:** SQLite (Development) / MySQL (Production)
* **Hosting:** PythonAnywhere

## ⚙️ Installation & Local Setup

Follow these steps to run PortfolioGenie on your local machine:

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/PortfolioGenie.git](https://github.com/YOUR_USERNAME/PortfolioGenie.git)
    cd PortfolioGenie
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv myvenv
    # Activate on Windows:
    myvenv\Scripts\activate
    # Activate on Mac/Linux:
    source myvenv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install django
    # If you have other dependencies, install them here
    ```

4.  **Run Migrations**
    ```bash
    python manage.py migrate
    ```

5.  **Create a Superuser (Admin)**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Start the Development Server**
    ```bash
    python manage.py runserver
    ```

7.  **Access the App**
    Open your browser and go to `http://127.0.0.1:8000/`

## 📂 Templates Included

1.  **SDE (Software Developer):** Focuses on technical skills, GitHub projects, and work history.
2.  **UI/UX Designer:** Visual-heavy layout with case study sections and Dribbble/Behance integration.
3.  **Photographer:** Minimalist gallery layout supporting high-resolution image grids.

## 🤝 Contributing

Contributions are welcome! Please fork the repository and create a pull request for any feature enhancements or bug fixes.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
