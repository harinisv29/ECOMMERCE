package com.novacart.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;
@Entity
@Table(name = "orders")
@Data
public class Order {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private Long userId;
    private Double totalAmount;
    private String status;
    private String paymentMethod;
    private String shippingAddress;
    private LocalDateTime createdAt = LocalDateTime.now();
}
