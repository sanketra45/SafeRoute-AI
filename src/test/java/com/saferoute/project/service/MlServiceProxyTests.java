package com.saferoute.project.service;

import com.saferoute.project.dto.RiskRequest;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.server.ResponseStatusException;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withStatus;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class MlServiceProxyTests {

    private RestTemplate restTemplate;
    private MockRestServiceServer server;
    private MlService mlService;

    @BeforeEach
    void setUp() {
        restTemplate = new RestTemplate();
        server = MockRestServiceServer.createServer(restTemplate);
        mlService = new MlService(restTemplate);
        ReflectionTestUtils.setField(mlService, "mlServiceUrl", "http://ml-service");
    }

    @Test
    void healthReportsRoutingReadyOnlyWhenModelAndTilesAreReady() {
        server.expect(requestTo("http://ml-service/health"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess("""
                        {"status":"ok","model_loaded":true,"routing_ready":true,
                         "tile_info":{"tiles_available":true,"valid_tiles":16,"invalid_tiles":0}}
                        """, MediaType.APPLICATION_JSON));

        var health = mlService.health();

        assertEquals("ok", health.get("status"));
        assertEquals(true, health.get("serviceReachable"));
        assertEquals(true, health.get("routingReady"));
        assertEquals(16, health.get("validTiles"));
        server.verify();
    }

    @Test
    void healthDistinguishesReachableButUnreadyService() {
        server.expect(requestTo("http://ml-service/health"))
                .andRespond(withSuccess("""
                        {"status":"ok","model_loaded":true,"routing_ready":false,
                         "tile_info":{"tiles_available":false,"valid_tiles":15,"invalid_tiles":1}}
                        """, MediaType.APPLICATION_JSON));

        var health = mlService.health();

        assertEquals(true, health.get("serviceReachable"));
        assertEquals(false, health.get("routingReady"));
        assertEquals(15, health.get("validTiles"));
        assertEquals(1, health.get("invalidTiles"));
        server.verify();
    }

    @Test
    void healthReportsUnavailableForColdStartOrConnectionFailure() {
        server.expect(requestTo("http://ml-service/health"))
                .andRespond(request -> {
                    throw new ResourceAccessException("connection timed out");
                });

        var health = mlService.health();

        assertEquals("offline", health.get("status"));
        assertEquals(false, health.get("serviceReachable"));
        assertEquals(false, health.get("routingReady"));
        assertTrue(health.get("error").toString().contains("timeout"));
        server.verify();
    }

    @Test
    void healthReportsReachableButDegradedForUpstreamHttpErrors() {
        server.expect(requestTo("http://ml-service/health"))
                .andRespond(withStatus(HttpStatus.SERVICE_UNAVAILABLE));

        var health = mlService.health();

        assertEquals("degraded", health.get("status"));
        assertEquals(true, health.get("serviceReachable"));
        assertEquals(false, health.get("routingReady"));
        server.verify();
    }

    @Test
    void healthReportsReachableButDegradedForInvalidPayloads() {
        server.expect(requestTo("http://ml-service/health"))
                .andRespond(withSuccess("not-json", MediaType.APPLICATION_JSON));

        var health = mlService.health();

        assertEquals("degraded", health.get("status"));
        assertEquals(true, health.get("serviceReachable"));
        assertEquals(false, health.get("routingReady"));
        server.verify();
    }

    @Test
    void riskPredictionDoesNotReturnFakeLowRiskWhenMlIsUnavailable() {
        server.expect(requestTo("http://ml-service/predict-risk"))
                .andExpect(method(HttpMethod.POST))
                .andRespond(withStatus(HttpStatus.SERVICE_UNAVAILABLE));

        ResponseStatusException exception = assertThrows(
                ResponseStatusException.class,
                () -> mlService.predictRisk(new RiskRequest()));

        assertEquals(HttpStatus.SERVICE_UNAVAILABLE, exception.getStatusCode());
        server.verify();
    }

    @Test
    void blackspotAndGeocodeQueriesAreProxiedToFlask() {
        server.expect(requestTo("http://ml-service/blackspots?risk=HIGH"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess("[]", MediaType.APPLICATION_JSON));
        server.expect(requestTo("http://ml-service/geocode?q=Nagpur&limit=8"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess("[]", MediaType.APPLICATION_JSON));

        assertTrue(mlService.getBlackspots("HIGH").isArray());
        assertTrue(mlService.geocode("Nagpur", 8).isArray());
        server.verify();
    }
}
