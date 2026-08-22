package com.novacart.controller;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
@Controller
public class CartController {
    @GetMapping("/cart")
    public String viewCart() { return "cart"; }
    @GetMapping("/checkout")
    public String viewCheckout() { return "checkout"; }
}
