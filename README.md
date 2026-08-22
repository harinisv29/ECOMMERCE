# NovaCart E-Commerce Platform

NovaCart is a fully functional, full-stack e-commerce portal powered by Java Spring Boot and a Python Machine Learning recommendation engine, operating on a real-world dataset of 5,000 fashion products.

## 🚀 Architecture
- **Backend:** Java Spring Boot (Spring Web, Spring Data JPA, Hibernate)
- **Database:** H2 In-Memory Database (No complex setup required)
- **Frontend:** Thymeleaf Templates styled with Bootstrap 5
- **Machine Learning Microservice:** Python FastAPI & Pandas
- **Dataset:** Kaggle Fashion Product Images Dataset (5,000 real items)

## ✨ Core Features
1. **Dynamic Catalog Initialization**
   - Automatically parses a massive CSV dataset (`styles.csv`) on server startup.
   - Populates the database with 5,000 real-world fashion products, parsing categories, brands, genders, and dynamic pricing.
   - Maps and serves high-quality local JPEG images dynamically via a custom Spring Resource Handler.

2. **Advanced Keyword Search**
   - Deep search functionality that scans multiple database columns simultaneously.
   - Users can search by Product Name, Brand, Category, or keyword descriptions (e.g., "Blue Casual Shirt").

3. **Smart Pagination**
   - The `/products` catalog dynamically paginates results (24 items per page).
   - Keeps browser performance fast and server memory usage low.

4. **Product Details & Similar Items**
   - Dedicated product pages showing stock status, simulated reviews, pricing, and descriptions.
   - Fetches and displays "Similar Products" powered by the ML Recommendation engine.

5. **Machine Learning Microservice (Port 8000)**
   - A standalone Python service built with FastAPI.
   - Uses a TF-IDF (Term Frequency-Inverse Document Frequency) algorithm to analyze product metadata.
   - Calculates Cosine Similarity to mathematically determine and recommend visually or categorically similar products.

## 🛠️ How to Run
1. **Start the ML Service:**
   Navigate to the `/ml` directory and run:
   ```bash
   python -m uvicorn app:app --port 8000
   ```
2. **Start the Java Backend:**
   Navigate to the `/backend` directory and run:
   ```bash
   mvn spring-boot:run
   ```
3. Open your browser and visit: **http://localhost:8080**
