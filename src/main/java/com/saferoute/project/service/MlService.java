package com.saferoute.project.service;

import com.fasterxml.jackson.databind.JsonNode;
import com.saferoute.project.dto.RiskRequest;
import com.saferoute.project.dto.RiskResponse;
import com.saferoute.project.dto.RouteRequest;
import com.saferoute.project.dto.RouteResponse;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.HttpStatusCodeException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.web.util.UriComponentsBuilder;

import java.net.URI;
import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Bridges Spring Boot → Python ML microservice.
 * The Python service is expected to run on ml.service.url (default: http://localhost:5001).
 */
@Service
public class MlService {

    private final RestTemplate restTemplate;

    public MlService(@Qualifier("mlRestTemplate") RestTemplate restTemplate) {
        this.restTemplate = restTemplate;
    }

    @Value("${ml.service.url:http://localhost:5001}")
    private String mlServiceUrl;

    public Map<String, Object> health() {
        try {
            ResponseEntity<Map> response = restTemplate.exchange(
                    mlServiceUrl + "/health",
                    HttpMethod.GET,
                    HttpEntity.EMPTY,
                    Map.class
            );
            Map<?, ?> upstream = response.getBody() == null ? Map.of() : response.getBody();
            boolean modelLoaded = Boolean.TRUE.equals(upstream.get("model_loaded"));
            boolean tilesAvailable = Boolean.TRUE.equals(upstream.get("tile_info") instanceof Map<?, ?> tileInfo
                    ? tileInfo.get("tiles_available") : null);
            boolean routingReady = response.getStatusCode().is2xxSuccessful()
                    && "ok".equals(upstream.get("status"))
                    && modelLoaded
                    && Boolean.TRUE.equals(upstream.get("routing_ready"));

            Map<String, Object> health = new LinkedHashMap<>();
            health.put("status", routingReady ? "ok" : "degraded");
            health.put("serviceReachable", true);
            health.put("routingReady", routingReady);
            health.put("modelLoaded", modelLoaded);
            health.put("tilesAvailable", tilesAvailable);
            health.put("validTiles", numberOrZero(
                    upstream.get("tile_info") instanceof Map<?, ?> tileInfo ? tileInfo.get("valid_tiles") : null));
            health.put("invalidTiles", numberOrZero(
                    upstream.get("tile_info") instanceof Map<?, ?> tileInfo ? tileInfo.get("invalid_tiles") : null));
            if (!routingReady) {
                health.put("error", "ML service responded but routing is not ready.");
            }
            return health;
        } catch (HttpStatusCodeException e) {
            return degradedHealth("ML service returned HTTP " + e.getStatusCode().value() + ".");
        } catch (ResourceAccessException e) {
            return unavailableHealth("ML service did not respond before the connection or read timeout.");
        } catch (RestClientException e) {
            return degradedHealth("ML service health response could not be processed.");
        }
    }

    public RiskResponse predictRisk(RiskRequest request) {
        try {
            ResponseEntity<RiskResponse> response = restTemplate.exchange(
                    mlServiceUrl + "/predict-risk",
                    HttpMethod.POST,
                    new HttpEntity<>(request, jsonHeaders()),
                    RiskResponse.class
            );
            return response.getBody();
        } catch (HttpStatusCodeException e) {
            throw new ResponseStatusException(e.getStatusCode(), "ML risk prediction request failed.", e);
        } catch (ResourceAccessException e) {
            throw new ResponseStatusException(
                    HttpStatus.SERVICE_UNAVAILABLE, "ML service is unavailable.", e);
        } catch (Exception e) {
            throw new ResponseStatusException(
                    HttpStatus.BAD_GATEWAY, "ML risk prediction response could not be processed.", e);
        }
    }

    public JsonNode getBlackspots(String risk) {
        URI uri = UriComponentsBuilder.fromHttpUrl(mlServiceUrl + "/blackspots")
                .queryParamIfPresent("risk", java.util.Optional.ofNullable(risk).filter(value -> !value.isBlank()))
                .build()
                .encode()
                .toUri();
        return getJson(uri, "blackspot data");
    }

    public JsonNode geocode(String query, int limit) {
        URI uri = UriComponentsBuilder.fromHttpUrl(mlServiceUrl + "/geocode")
                .queryParam("q", query)
                .queryParam("limit", Math.min(Math.max(limit, 1), 15))
                .build()
                .encode()
                .toUri();
        return getJson(uri, "geocoding");
    }

    private JsonNode getJson(URI uri, String operation) {
        try {
            ResponseEntity<JsonNode> response = restTemplate.exchange(
                    uri, HttpMethod.GET, HttpEntity.EMPTY, JsonNode.class);
            return response.getBody();
        } catch (HttpStatusCodeException e) {
            throw new ResponseStatusException(e.getStatusCode(), "ML " + operation + " request failed.", e);
        } catch (ResourceAccessException e) {
            throw new ResponseStatusException(
                    HttpStatus.SERVICE_UNAVAILABLE, "ML service is unavailable.", e);
        } catch (RuntimeException e) {
            throw new ResponseStatusException(
                    HttpStatus.BAD_GATEWAY, "ML " + operation + " response could not be processed.", e);
        }
    }

    public RouteResponse getSafeRoute(RouteRequest request) {
        try {
            ResponseEntity<RouteResponse> response = restTemplate.exchange(
                    mlServiceUrl + "/safe-route",
                    HttpMethod.POST,
                    new HttpEntity<>(request, jsonHeaders()),
                    RouteResponse.class
            );
            RouteResponse body = response.getBody();
            if (body == null || (body.getSafeRoute() == null && body.getFastRoute() == null)) {
                throw new IllegalStateException("Routing service returned no route geometry");
            }
            return body;
        } catch (HttpStatusCodeException e) {
            throw new ResponseStatusException(e.getStatusCode(), "ML route calculation failed.", e);
        } catch (ResourceAccessException e) {
            throw new ResponseStatusException(
                    HttpStatus.SERVICE_UNAVAILABLE, "ML service is unavailable.", e);
        } catch (Exception e) {
            throw new ResponseStatusException(
                    HttpStatus.BAD_GATEWAY, "ML route response could not be processed.", e);
        }
    }

    private Map<String, Object> unavailableHealth(String message) {
        Map<String, Object> health = new LinkedHashMap<>();
        health.put("status", "offline");
        health.put("serviceReachable", false);
        health.put("routingReady", false);
        health.put("modelLoaded", false);
        health.put("tilesAvailable", false);
        health.put("error", message);
        return health;
    }

    private Map<String, Object> degradedHealth(String message) {
        Map<String, Object> health = new LinkedHashMap<>();
        health.put("status", "degraded");
        health.put("serviceReachable", true);
        health.put("routingReady", false);
        health.put("modelLoaded", false);
        health.put("tilesAvailable", false);
        health.put("error", message);
        return health;
    }

    private int numberOrZero(Object value) {
        return value instanceof Number number ? number.intValue() : 0;
    }

    private HttpHeaders jsonHeaders() {
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        return headers;
    }
}
