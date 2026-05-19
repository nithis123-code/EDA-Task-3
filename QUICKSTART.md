# 🚀 QUICK START GUIDE - Bookstore API

## ⚡ Fast Setup (5 Minutes)

### Prerequisites
✅ Java 17+ installed
✅ Maven installed (or use IDE's built-in Maven)

### Option 1: Using Maven (Recommended)
```bash
# Navigate to project directory
cd bookstore-api

# Build and Run
mvn spring-boot:run
```

### Option 2: Using Scripts
**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

### Option 3: Using IDE
1. Open the project in IntelliJ IDEA or Eclipse
2. Right-click on `BookstoreApplication.java`
3. Select "Run BookstoreApplication"

---

## 🎯 Access Points

Once the application starts, you'll see:

```
========================================
✓ Bookstore API Started Successfully!
========================================
📚 API Base URL: http://localhost:8080
📖 Swagger UI: http://localhost:8080/swagger-ui.html
🗄️  H2 Console: http://localhost:8080/h2-console
========================================
```

### 1. Test with Swagger UI (EASIEST)
🔗 **http://localhost:8080/swagger-ui.html**
- Click on any endpoint
- Click "Try it out"
- Fill in parameters
- Click "Execute"
- See response instantly!

### 2. Import Postman Collection
- Open Postman
- Import `Bookstore-API.postman_collection.json`
- Run pre-configured requests

### 3. View Database
🔗 **http://localhost:8080/h2-console**
- JDBC URL: `jdbc:h2:mem:bookstore`
- Username: `sa`
- Password: (leave blank)

---

## 📝 Sample API Calls

### Get All Books
```bash
curl http://localhost:8080/api/books
```

### Search Books
```bash
curl "http://localhost:8080/api/books/search?keyword=potter"
```

### Create Author
```bash
curl -X POST http://localhost:8080/api/authors \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Author","country":"India","birthYear":1990}'
```

### Get Low Stock Books
```bash
curl "http://localhost:8080/api/books/low-stock?threshold=10"
```

---

## 📦 Project Structure
```
bookstore-api/
├── src/main/java/com/nithish/bookstore/
│   ├── BookstoreApplication.java      # Main class
│   ├── model/                         # Entity classes
│   ├── repository/                    # Data access
│   ├── service/                       # Business logic
│   ├── controller/                    # REST endpoints
│   ├── exception/                     # Error handling
│   └── config/                        # Configuration
├── pom.xml                            # Dependencies
├── README.md                          # Full documentation
└── Bookstore_API_Project_Report.pdf   # Project report
```

---

## 🎓 For Interview Preparation

**Most Important Files to Review:**
1. `BookController.java` - REST endpoints
2. `BookService.java` - Business logic
3. `BookRepository.java` - Database queries
4. `Book.java` & `Author.java` - Entity models
5. `GlobalExceptionHandler.java` - Error handling

**Key Concepts to Explain:**
- RESTful API design
- Spring Boot architecture
- JPA relationships (ManyToOne, OneToMany)
- Pagination and sorting
- Exception handling

---

## 🐛 Troubleshooting

**Port 8080 already in use?**
```bash
# Change port in application.properties
server.port=8081
```

**Maven build fails?**
```bash
mvn clean install -U
```

**Can't access H2 Console?**
- Verify URL: `jdbc:h2:mem:bookstore`
- Check console is enabled in application.properties

---

## ✅ Success Checklist

- [ ] Application starts without errors
- [ ] Swagger UI loads at http://localhost:8080/swagger-ui.html
- [ ] Can view sample books in H2 Console
- [ ] GET /api/books returns 10 sample books
- [ ] Can create a new author via POST
- [ ] Can search books by keyword

---

## 📞 Need Help?

Check the full README.md for detailed documentation and troubleshooting.

**Created by Nithish - Java Internship Project**
