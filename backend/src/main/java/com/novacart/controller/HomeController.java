package com.novacart.controller;

import com.novacart.repository.ProductRepository;
import com.novacart.service.MLServiceClient;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class HomeController {
    
    @Autowired
    private ProductRepository productRepository;
    
    @Autowired
    private MLServiceClient mlServiceClient;

    @GetMapping("/")
    public String index(Model model) {
        // Fetch first 8 products for featured
        model.addAttribute("featuredProducts", productRepository.findAll(PageRequest.of(0, 8)).getContent());
        model.addAttribute("recommendations", productRepository.findAll(PageRequest.of(1, 4)).getContent());
        return "index";
    }
}
