import os

base_dir = r'c:\Harini_code\novacart\backend\src\main\java\com\novacart'
files = {
    'NovacartApplication.java': '''package com.novacart;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class NovacartApplication {
    public static void main(String[] args) {
        SpringApplication.run(NovacartApplication.class, args);
    }
}
''',
    'entity/User.java': '''package com.novacart.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

@Entity
@Table(name = "users")
@Data
public class User {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;
    @Column(unique = true)
    private String email;
    private String phone;
    private String password;
    private String role;
    private LocalDateTime createdAt = LocalDateTime.now();
}
''',
    'entity/Product.java': '''package com.novacart.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

@Entity
@Table(name = "products")
@Data
public class Product {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @Column(unique = true)
    private String sku;
    private String name;
    private String brand;
    private String category;
    @Column(columnDefinition="TEXT")
    private String description;
    private Double price;
    private Double discountPercentage;
    private Double rating;
    private Integer reviewCount;
    private Integer stock;
    private String imageUrl;
    private String imageUrl2;
    private String imageUrl3;
    private String imageUrl4;
    private LocalDateTime createdAt = LocalDateTime.now();
}
''',
    'repository/ProductRepository.java': '''package com.novacart.repository;
import com.novacart.entity.Product;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ProductRepository extends JpaRepository<Product, Long> {
    Page<Product> findByCategory(String category, Pageable pageable);
    Page<Product> findByNameContainingIgnoreCase(String name, Pageable pageable);
}
''',
    'repository/UserRepository.java': '''package com.novacart.repository;
import com.novacart.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
}
'''
}

for filepath, content in files.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)
print("Basic scaffolding complete.")
