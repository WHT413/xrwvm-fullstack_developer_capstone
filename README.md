# Full Stack Car Dealerships Review Portal

**IBM Full Stack Software Developer Capstone Project**

A full-stack web application that enables users to browse car dealerships across the United States, filter dealerships by state, view dealer details and customer reviews with automated sentiment analysis, and submit new dealership reviews after registering and logging in.

## Architecture & Tech Stack

- **Backend Web Framework:** Django (Python) with SQLite for user authentication (`User`) and car catalog (`CarMake`, `CarModel`)
- **Frontend UI:** React (`Login`, `Register`, `Dealers`, `Dealer`, `PostReview`) + Bootstrap static pages (`Home.html`, `About.html`, `Contact.html`)
- **Dealerships & Reviews Microservice:** Node.js + Express + MongoDB (Mongoose)
- **Sentiment Analyzer Microservice:** Flask + NLTK VADER Sentiment Intensity Analyzer
- **CI/CD & Deployment:** GitHub Actions (Flake8 + JSHint linting), Docker, and Kubernetes / IBM Cloud Code Engine
