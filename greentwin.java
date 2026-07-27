package com.greentwin.api;

import org.springframework.web.bind.annotation.*;
import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/twin")
@CrossOrigin(origins = "*")
public class GreenTwinController {

    // Record structure for input data mapping
    public record DigitalTwinRequest(String propertyType, double areaSqFt, double monthlyBill) {}

    @GetMapping("/health")
    public Map<String, String> getSystemHealth() {
        Map<String, String> healthStatus = new HashMap<>();
        healthStatus.put("status", "UP");
        healthStatus.put("system", "GreenTwin Java Service Engine");
        return healthStatus;
    }

    @PostMapping("/register")
    public Map<String, Object> registerDigitalTwin(@RequestBody DigitalTwinRequest request) {
        Map<String, Object> response = new HashMap<>();
        
        // Generate a simulated unique Digital Twin ID
        String twinId = "GT-" + ((int) (Math.random() * 900000) + 100000);
        
        response.put("twinId", twinId);
        response.put("message", "Digital Twin successfully registered in central database.");
        response.put("propertyType", request.propertyType());
        response.put("initialScore", 85);
        
        return response;
    }
}