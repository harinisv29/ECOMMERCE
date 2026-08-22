package com.novacart.entity;
import jakarta.persistence.*;
import lombok.Data;
@Entity
@Data
public class Cart {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private Long userId;
    private Long productId;
    private Integer quantity;
}
