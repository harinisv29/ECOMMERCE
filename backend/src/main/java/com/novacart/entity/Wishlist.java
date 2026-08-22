package com.novacart.entity;
import jakarta.persistence.*;
import lombok.Data;
@Entity
@Data
public class Wishlist {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private Long userId;
    private Long productId;
}
