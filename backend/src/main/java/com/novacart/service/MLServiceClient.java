package com.novacart.service;

import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import java.util.List;
import java.util.ArrayList;

@Service
public class MLServiceClient {
    
    private final RestTemplate restTemplate = new RestTemplate();
    private final String ML_API_URL = "http://localhost:8000";

    public List<?> getRecommendations(Long userId) {
        try {
            return restTemplate.getForObject(ML_API_URL + "/recommend/" + userId, List.class);
        } catch (Exception e) {
            return new ArrayList<>();
        }
    }
    
    public List<?> getSimilarProducts(Long productId) {
        try {
            return restTemplate.getForObject(ML_API_URL + "/similar/" + productId, List.class);
        } catch (Exception e) {
            return new ArrayList<>();
        }
    }
}
