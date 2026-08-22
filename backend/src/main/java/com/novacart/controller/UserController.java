package com.novacart.controller;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
@Controller
public class UserController {
    @GetMapping("/account")
    public String account() { return "account"; }
    @GetMapping("/wishlist")
    public String wishlist() { return "wishlist"; }
}
