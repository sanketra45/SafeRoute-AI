package com.saferoute.project.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.saferoute.project.service.MlService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/api/ml")
@RequiredArgsConstructor
public class MlProxyController {

    private final MlService mlService;

    @GetMapping("/health")
    public Map<String, Object> health() {
        return mlService.health();
    }

    @GetMapping("/blackspots")
    public JsonNode blackspots(@RequestParam(required = false) String risk) {
        return mlService.getBlackspots(risk);
    }

    @GetMapping("/geocode")
    public JsonNode geocode(
            @RequestParam(defaultValue = "") String q,
            @RequestParam(defaultValue = "8") int limit) {
        return mlService.geocode(q, limit);
    }
}
