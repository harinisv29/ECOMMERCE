package com.novacart.config;

import com.novacart.entity.Product;
import com.novacart.repository.ProductRepository;
import com.opencsv.CSVReader;
import jakarta.annotation.PostConstruct;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.List;

@Component
public class DataInit {

    @Autowired
    private ProductRepository productRepository;

    @PostConstruct
    public void init() {
        if (productRepository.count() == 0) {
            System.out.println("Starting batch import of Fashion catalog...");
            String csvFile = "../data/dataset/fashion-dataset/styles.csv";
            
            try (CSVReader reader = new CSVReader(new FileReader(csvFile))) {
                String[] lineInArray;
                // Skip header
                reader.readNext();
                
                List<Product> batch = new ArrayList<>();
                int count = 0;
                
                while ((lineInArray = reader.readNext()) != null) {
                    if(lineInArray.length < 10) continue;
                    try {
                        Product p = new Product();
                        p.setSku(lineInArray[0]); // id
                        p.setName(lineInArray[9]); // productDisplayName
                        p.setBrand(lineInArray[1] + " " + lineInArray[2]); // gender + masterCategory
                        p.setCategory(lineInArray[3]); // subCategory
                        p.setDescription(lineInArray[5] + " " + lineInArray[4] + " for " + lineInArray[1]);
                        
                        // Fake prices/ratings
                        p.setPrice(Math.round((Math.random() * 80 + 20) * 100.0) / 100.0);
                        p.setDiscountPercentage(0.0);
                        p.setRating(4.5);
                        p.setReviewCount((int)(Math.random() * 200));
                        p.setStock(100);
                        
                        // Image mapped to local static handler
                        p.setImageUrl("/images/" + lineInArray[0] + ".jpg");
                        
                        batch.add(p);
                        count++;
                        
                        if (batch.size() == 500) {
                            productRepository.saveAll(batch);
                            batch.clear();
                            System.out.println("Imported a batch of 500 products...");
                        }
                        
                        if (count >= 5000) break; // Limit to 5000 so it doesn't take forever
                        
                    } catch (Exception e) {
                        // Skip malformed row
                    }
                }
                if (!batch.isEmpty()) {
                    productRepository.saveAll(batch);
                }
                System.out.println("Finished import. Total products: " + count);
            } catch (Exception e) {
                e.printStackTrace();
                System.out.println("Error reading CSV: " + e.getMessage());
            }
        }
    }
}
