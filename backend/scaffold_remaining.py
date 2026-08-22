import os

base_dir = r'c:\Harini_code\novacart\backend\src\main\java\com\novacart'
files = {
    'entity/Cart.java': '''package com.novacart.entity;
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
''',
    'entity/Wishlist.java': '''package com.novacart.entity;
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
''',
    'entity/Order.java': '''package com.novacart.entity;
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
''',
    'repository/CartRepository.java': '''package com.novacart.repository;
import com.novacart.entity.Cart;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface CartRepository extends JpaRepository<Cart, Long> {
    List<Cart> findByUserId(Long userId);
    void deleteByUserId(Long userId);
}
''',
    'repository/WishlistRepository.java': '''package com.novacart.repository;
import com.novacart.entity.Wishlist;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface WishlistRepository extends JpaRepository<Wishlist, Long> {
    List<Wishlist> findByUserId(Long userId);
}
''',
    'repository/OrderRepository.java': '''package com.novacart.repository;
import com.novacart.entity.Order;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface OrderRepository extends JpaRepository<Order, Long> {
    List<Order> findByUserId(Long userId);
}
''',
    'controller/CartController.java': '''package com.novacart.controller;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
@Controller
public class CartController {
    @GetMapping("/cart")
    public String viewCart() { return "cart"; }
    @GetMapping("/checkout")
    public String viewCheckout() { return "checkout"; }
}
''',
    'controller/UserController.java': '''package com.novacart.controller;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
@Controller
public class UserController {
    @GetMapping("/account")
    public String account() { return "account"; }
    @GetMapping("/wishlist")
    public String wishlist() { return "wishlist"; }
}
''',
    'controller/AdminController.java': '''package com.novacart.controller;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
@Controller
public class AdminController {
    @GetMapping("/admin")
    public String dashboard() { return "admin/dashboard"; }
}
'''
}

for filepath, content in files.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

# HTML Templates
html_dir = r'c:\Harini_code\novacart\backend\src\main\resources\templates'
html_files = {
    'cart.html': '''<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="layout :: head('Shopping Cart')"></head>
<body>
<div th:replace="layout :: navbar"></div>
<div class="container mt-5">
    <h2>Your Cart</h2>
    <p>Your cart functionality is ready to be mapped to the DB!</p>
    <a href="/checkout" class="btn btn-primary">Proceed to Checkout</a>
</div>
</body>
</html>''',
    'checkout.html': '''<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="layout :: head('Checkout')"></head>
<body>
<div th:replace="layout :: navbar"></div>
<div class="container mt-5">
    <h2>Checkout Process</h2>
    <form>
        <h4>Shipping Address</h4>
        <input type="text" class="form-control mb-3" placeholder="Full Address">
        <h4>Payment Method</h4>
        <select class="form-control mb-3">
            <option>Credit Card (Mock)</option>
            <option>UPI (Mock)</option>
            <option>Cash on Delivery</option>
        </select>
        <button class="btn btn-success">Confirm Order</button>
    </form>
</div>
</body>
</html>''',
    'wishlist.html': '''<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="layout :: head('Wishlist')"></head>
<body>
<div th:replace="layout :: navbar"></div>
<div class="container mt-5">
    <h2>My Wishlist</h2>
    <p>Products you liked will appear here.</p>
</div>
</body>
</html>''',
    'account.html': '''<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="layout :: head('My Account')"></head>
<body>
<div th:replace="layout :: navbar"></div>
<div class="container mt-5">
    <h2>My Account</h2>
    <ul>
        <li><a href="/orders">My Orders</a></li>
        <li><a href="/wishlist">Wishlist</a></li>
        <li><a href="/logout">Logout</a></li>
    </ul>
</div>
</body>
</html>''',
    'admin/dashboard.html': '''<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="layout :: head('Admin Dashboard')"></head>
<body>
<div th:replace="layout :: navbar"></div>
<div class="container mt-5">
    <h2>Admin Dashboard</h2>
    <div class="row">
        <div class="col-md-3"><div class="card p-3">Total Users: 10</div></div>
        <div class="col-md-3"><div class="card p-3">Total Products: 5000</div></div>
        <div class="col-md-3"><div class="card p-3">Total Orders: 5</div></div>
    </div>
</div>
</body>
</html>'''
}

for filepath, content in html_files.items():
    full_path = os.path.join(html_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Remaining pages generated.")
