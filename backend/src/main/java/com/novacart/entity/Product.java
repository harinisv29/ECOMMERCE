package com.novacart.entity;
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
