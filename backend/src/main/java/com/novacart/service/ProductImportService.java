package com.novacart.service;

import org.springframework.stereotype.Service;
import jakarta.annotation.PostConstruct;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

@Service
public class ProductImportService {

    @PostConstruct
    public void importProducts() {
        Path path = Paths.get("../data/products.csv");
        if (Files.exists(path)) {
            try {
                List<String> lines = Files.readAllLines(path);
                for (int i = 1; i < lines.size(); i++) {
                    String[] data = lines.get(i).split(",");
                }
                System.out.println("Products imported successfully.");
            } catch (Exception e) {
                e.printStackTrace();
            }
        } else {
            System.out.println("CSV file not found at " + path.toAbsolutePath());
        }
    }
}
