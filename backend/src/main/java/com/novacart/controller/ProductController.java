package com.novacart.controller;

import com.novacart.entity.Product;
import com.novacart.repository.ProductRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;

@Controller
public class ProductController {

    @Autowired
    private ProductRepository productRepository;

    @GetMapping("/products")
    public String listProducts(@RequestParam(defaultValue = "0") int page, 
                               @RequestParam(required = false) String search, 
                               Model model) {
        if (page < 0) page = 0;
        Page<Product> productPage;
        if (search != null && !search.isEmpty()) {
            productPage = productRepository.searchByKeyword(search, PageRequest.of(page, 24));
        } else {
            productPage = productRepository.findAll(PageRequest.of(page, 24));
        }
        
        model.addAttribute("products", productPage.getContent());
        model.addAttribute("currentPage", page);
        model.addAttribute("totalPages", productPage.getTotalPages());
        model.addAttribute("search", search);
        return "products";
    }

    @GetMapping("/products/{id}")
    public String productDetail(@PathVariable Long id, Model model) {
        Product product = productRepository.findById(id).orElse(null);
        model.addAttribute("product", product);
        model.addAttribute("similarProducts", productRepository.findAll(PageRequest.of(0, 4)).getContent());
        return "product-detail";
    }
}
