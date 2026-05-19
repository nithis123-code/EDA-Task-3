# 📚 Bookstore REST API

A comprehensive RESTful API for managing a bookstore's inventory, built with Spring Boot and H2 Database.

## 🎯 Project Overview

This project implements a complete backend API for managing books and authors in a bookstore. It demonstrates professional Spring Boot development practices including:
- RESTful API design
- Spring Data JPA with H2 database
- Comprehensive CRUD operations
- Advanced filtering, pagination, and sorting
- API documentation with Swagger/OpenAPI
- Exception handling and validation

## 👨‍💻 Author
**Nithish** - B.Tech Mechanical Engineering Student
SRK Institute of Technology, Vijayawada

## 🛠️ Technologies Used

- **Java**: 17
- **Spring Boot**: 3.2.0
- **Spring Data JPA**: Database access and ORM
- **H2 Database**: In-memory database
- **Lombok**: Reduces boilerplate code
- **Springdoc OpenAPI**: API documentation (Swagger UI)
- **Maven**: Build and dependency management
- **Jakarta Validation**: Input validation

## ✨ Features

### Author Management
- ✅ Create, Read, Update, Delete authors
- ✅ Search authors by name
- ✅ Filter authors by country
- ✅ Pagination and sorting support
- ✅ View authors with their books

### Book Management
- ✅ Complete CRUD operations
- ✅ Search books by title/description
- ✅ Filter by genre, price range, publication year
- ✅ Get books by author
- ✅ Track inventory with stock management
- ✅ Low stock alerts
- ✅ Advanced multi-criteria filtering
- ✅ Pagination and sorting

### Additional Features
- ✅ Comprehensive input validation
- ✅ Global exception handling
- ✅ RESTful URL design
- ✅ Swagger UI for API testing
- ✅ H2 Console for database inspection
- ✅ Sample data pre-loaded

## 📋 Prerequisites

- Java 17 or higher
- Maven 3.6+
- Any IDE (IntelliJ IDEA, Eclipse, VS Code)

## 🚀 Installation & Setup

### 1. Clone or Download the Project
```bash
cd bookstore-api
```

### 2. Build the Project
```bash
mvn clean install
```

### 3. Run the Application
```bash
mvn spring-boot:run
```

The application will start on **http://localhost:8080**

## 📍 API Endpoints

### Author Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/authors` | Create new author |
| GET | `/api/authors` | Get all authors (paginated) |
| GET | `/api/authors/{id}` | Get author by ID |
| PUT | `/api/authors/{id}` | Update author |
| DELETE | `/api/authors/{id}` | Delete author |
| GET | `/api/authors/search?keyword={keyword}` | Search authors |
| GET | `/api/authors/country/{country}` | Get authors by country |
| GET | `/api/authors/{id}/with-books` | Get author with books |

### Book Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/books` | Create new book |
| GET | `/api/books` | Get all books (paginated) |
| GET | `/api/books/{id}` | Get book by ID |
| PUT | `/api/books/{id}` | Update book |
| DELETE | `/api/books/{id}` | Delete book |
| GET | `/api/books/search?keyword={keyword}` | Search books |
| GET | `/api/books/genre/{genre}` | Get books by genre |
| GET | `/api/books/author/{authorId}` | Get books by author |
| GET | `/api/books/price-range?minPrice=X&maxPrice=Y` | Filter by price |
| GET | `/api/books/filter` | Multi-criteria filter |
| GET | `/api/books/low-stock?threshold={number}` | Get low stock books |
| PATCH | `/api/books/{id}/stock?quantity={number}` | Update stock |

## 🔧 API Testing

### Using Swagger UI
1. Open browser: http://localhost:8080/swagger-ui.html
2. Explore and test all endpoints interactively
3. View request/response schemas

### Using Postman
Import the provided Postman collection: `Bookstore-API.postman_collection.json`

### Sample API Calls

#### Create Author
```bash
curl -X POST http://localhost:8080/api/authors \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Paulo Coelho",
    "biography": "Brazilian lyricist and novelist",
    "country": "Brazil",
    "birthYear": 1947,
    "email": "paulo@example.com"
  }'
```

#### Create Book
```bash
curl -X POST http://localhost:8080/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Alchemist",
    "isbn": "978-0062315007",
    "description": "A magical tale about following your dreams",
    "price": 399.99,
    "publicationYear": 1988,
    "genre": "Fiction",
    "publisher": "HarperOne",
    "pages": 208,
    "language": "English",
    "stockQuantity": 100,
    "author": {"id": 1}
  }'
```

#### Get All Books (Paginated)
```bash
curl "http://localhost:8080/api/books?page=0&size=10&sortBy=title&sortDir=asc"
```

#### Search Books
```bash
curl "http://localhost:8080/api/books/search?keyword=potter&page=0&size=10"
```

#### Filter Books
```bash
curl "http://localhost:8080/api/books/filter?genre=Fantasy&minPrice=200&maxPrice=500&page=0&size=10"
```

## 🗄️ Database Access

### H2 Console
- URL: http://localhost:8080/h2-console
- JDBC URL: `jdbc:h2:mem:bookstore`
- Username: `sa`
- Password: *(leave blank)*

## 📊 Sample Data

The application comes pre-loaded with:
- **5 Authors**: J.K. Rowling, George R.R. Martin, J.R.R. Tolkien, Agatha Christie, Stephen King
- **10 Books**: Including Harry Potter, Game of Thrones, Lord of the Rings, etc.

## 🔍 Key Learning Points

### 1. RESTful API Design
- Proper HTTP methods (GET, POST, PUT, DELETE, PATCH)
- Resource-based URL structure
- Appropriate status codes

### 2. Spring Boot Architecture
- Controller-Service-Repository pattern
- Dependency injection with `@Autowired`
- Component scanning and auto-configuration

### 3. Spring Data JPA
- Entity relationships (`@ManyToOne`, `@OneToMany`)
- Custom query methods
- JPQL queries with `@Query`
- Pagination and sorting

### 4. Validation & Exception Handling
- Jakarta Bean Validation (`@Valid`, `@NotBlank`, etc.)
- Global exception handler with `@RestControllerAdvice`
- Custom exceptions

### 5. API Documentation
- Springdoc OpenAPI integration
- Swagger annotations
- Interactive API testing

## 📝 Interview Preparation

### Common Questions You Should Prepare:

1. **What is REST?**
   - Representational State Transfer
   - Architectural style for web services
   - Uses HTTP methods and status codes

2. **Explain the project architecture**
   - Controller: Handles HTTP requests
   - Service: Business logic layer
   - Repository: Data access layer
   - Model: Entity classes

3. **What is JPA?**
   - Java Persistence API
   - ORM (Object-Relational Mapping)
   - Maps Java objects to database tables

4. **How does pagination work?**
   - Uses `Pageable` interface
   - Reduces data transfer
   - Improves performance

5. **What are HTTP status codes?**
   - 200 OK, 201 Created
   - 400 Bad Request, 404 Not Found
   - 500 Internal Server Error

## 🎓 Challenges Faced & Solutions

1. **Challenge**: Preventing deletion of authors with books
   **Solution**: Added validation in service layer

2. **Challenge**: Handling duplicate ISBNs
   **Solution**: Unique constraint + validation check

3. **Challenge**: Complex filtering with multiple criteria
   **Solution**: Custom JPQL query with optional parameters

## 🚀 Future Enhancements

- [ ] User authentication & authorization
- [ ] Order management system
- [ ] Shopping cart functionality
- [ ] Payment integration
- [ ] Email notifications
- [ ] MySQL/PostgreSQL instead of H2

## 📄 License

This project is created for educational purposes as part of internship requirements.

## 📞 Contact

**Nithish**
- Email: [Your Email]
- LinkedIn: [Your LinkedIn]
- GitHub: [Your GitHub]

---

**Created as part of Java Development Internship Project**
